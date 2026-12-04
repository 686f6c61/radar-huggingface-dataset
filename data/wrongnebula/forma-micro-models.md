# wrongnebula/forma-micro-models

## Resumen

Forma Micro-Models es una colección de dos micro-MLP cuantizados a `int4` desarrollados por wrongnebula para el motor de modelado 3D poliedrico headless Forma (`forma-3d`), escrito en Rust puro y compilable a WebAssembly. Estos dos modelos, con una huella total de 1.466 bytes, no generan texto ni imágenes: actúan como controladores de políticas que seleccionan estrategias de desplegado UV (UV unwrapping) y preclasifican cortes de partición de charts 2D dentro del pipeline geométrico del motor.

El problema que resuelven es concreto: los parámetros fijos de desplegado UV fallan ante geometrías diversas, y evaluar exhaustivamente todas las soluciones LSCM (least-squares conformal maps) por malla resulta caro. En lugar de ello, estos modelos leen invariantes geométricos baratos de calcular y eligen de forma adaptativa la mejor estrategia en microsegundos, sin GPU y con determinismo bit-exacto entre `x86_64`, `aarch64` y `wasm32`.

Son relevantes como ejemplo extremo de despliegue de redes neuronales en el borde (TinyML): modelos sub-kilobyte, enteros puros, integrados directamente en un binario Rust/WASM y ejecutados en CPU con latencias de 1 a 15 microsegundos. No son modelos de lenguaje ni tienen capacidades generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (micro-MLP) con cuantizacion int4; dos cabezas: `uv_strategy_int4` (16→24→16→12) y `uv_split_ranker_int4` (16→24→12→1) |
| Parametros totales | 1.644 pesos int4 (960 + 684) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada fija de 16 features) |
| Tipos de cuantizacion | int4 (empaquetado, 822 bytes empaquetados) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (con script de inferencia de referencia en NumPy) |

## Arquitectura y entrenamiento

Cada modelo es un perceptrón multicapa puro de enteros con activaciones y aritmética `i32`, cuantizado a 4 bits mediante Quantization-Aware Training (QAT). El controlador de estrategia UV toma 16 invariantes geométricos normalizados (logaritmo de caras y vértices, relaciones de aspecto de la caja envolvente, fracción de aristas coplanares, cóncavas y afiladas, giro diedro medio, genus topológico, etc.) y produce valores Q en `int32` para 12 estrategias de desplegado y empaquetado MaxRects, seleccionando el `argmax`. El preclasificador de cortes de chart evalúa 28 cortes candidatos (4 orientaciones de eje × 7 fracciones de corte) mediante 16 features de proyección 2D baratas, de modo que el motor solo ejecuta LSCM disperso sobre los Top-K.

El entrenamiento del controlador se planteó como un bandido contextual sobre 706 mallas procedurales sintéticas de 18 familias geométricas, validado en 178 mallas estrictamente disjuntas. El preclasificador se validó con 93,5 % de recall Top-3 sobre 828 grupos de cortes no vistos, con un regret medio de 0,0045 frente a 0,0332 de la heurística geométrica (reducción de 7,4×). No hay datos sobre composición del dataset más allá de las familias procedurales ni sobre uso de RLHF/DPO (no aplica).

## Capacidades

- Selección adaptativa de estrategia de desplegado UV por malla entre 12 políticas (baseline equilibrada, curved, concave agresiva, strip slicer, y regímenes para placas perforadas, domos, raíles barridos y ensamblajes de alta poligonización).
- Preclasificación de cortes de partición de charts 2D cóncavos, en L, en U o perforados, para reducir el número de solves LSCM costosos.
- Inferencia determinista bit-exacta en CPU y WASM, sin GPU ni dependencias externas.
- Ejecución integrada en el motor Forma vía CLI, MCP o WASM.
- Inferencia de referencia en Python (NumPy + safetensors) que reproduce la aritmética `i32` de Rust bit a bit.
- No soporta tool calling, agentes, razonamiento multi-paso, multilingüismo ni generación de texto.

## Casos de uso

- Exportación `.glb` con UVs automáticos: al ejecutar `forma-3d eval`, el controlador elige la política de desplegado adecuada para cada malla sin intervención manual, evitando UVs solapadas o estiradas.
- Modelado asistido por agentes de IA: el motor expone estos modelos vía MCP, de modo que un agente puede generar geometría CAD y obtener desplegados UV válidos de forma determinista y reproducible.
- Procesamiento de ensamblajes CAD de alta poligonización: la política de alta poligonización y el preclasificador reducen el coste de partición de charts en mallas con muchas islas pequeñas.
- Aplicaciones WebAssembly en el navegador: al compilar a `wasm32` con huella sub-kilobyte, el desplegado UV se ejecuta en cliente sin backend ni GPU.
- Pipelines de fabricación y prototipado: piezas prismáticas, placas perforadas y domos curvos obtienen estrategias específicas que evitan espacio desperdiciado en el atlas.
- Validación reproducible en investigación: el script de inferencia NumPy permite auditar el comportamiento del modelo fuera del binario Rust, útil para reproducibilidad y pruebas de regresión.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Recall Top-3 (preclasificador, validacion) | 93,5 % sobre 828 grupos de cortes no vistos |
| Regret medio (modelo vs. heuristica geometrica) | 0,0045 vs. 0,0332 (7,4× de reduccion) |
| Latencia controlador de estrategia | ~1 µs (CPU/WASM) |
| Latencia preclasificador (28 cortes) | ~15 µs (CPU/WASM) |
| Mallas de entrenamiento / validacion | 706 / 178 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; 0 bytes de VRAM (ejecución en CPU/WASM).
- Huella de almacenamiento: 1.466 bytes totales; 822 bytes de pesos empaquetados.
- GPU recomendadas: ninguna; funciona en cualquier CPU `x86_64` o `aarch64` y en `wasm32`.
- Cabe en cualquier dispositivo, incluidos microcontroladores y navegadores.
- Despliegue: integrado en `forma-3d` (CLI, MCP, WASM); inferencia de referencia en Python con NumPy y safetensors. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~1 µs para el controlador y ~15 µs para el preclasificador sobre los 28 cortes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Forma Micro-Models | 1.644 pesos int4 | no aplica (16 features) | Politicas UV y ranking de cortes | GPL-3.0 | Hugging Face + `forma-3d` |
| Heuristica geometrica fija (baseline del autor) | 0 | no aplica | Misma tarea | — | Integrada en el motor |
| Alternativas TinyML genericas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables publicados en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni responde a prompts; su uso esta acotado al pipeline de desplegado UV de Forma.
- Entrenado exclusivamente sobre mallas procedurales sinteticas de 18 familias; puede generalizar mal a geometrías reales fuera de esa distribucion.
- El controlador elige entre 12 politicas predefinidas; no inventa estrategias nuevas ni ajusta parametros continuos.
- El preclasificador solo ordena 28 cortes candidatos; si el corte optimo no esta en ese conjunto, el recall cae.
- Licencia GPL-3.0: el uso comercial requiere cumplir las obligaciones copyleft de la GPL, lo que puede condicionar la integracion en productos propietarios.
- Riesgo de sesgo hacia las familias geometricas sobrerrepresentadas en el entrenamiento (p. ej. prismas y placas frente a organicos).
- Sin datos publicados de rendimiento en mallas reales de produccion ni de robustez ante geometria degenerada.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; ecosistema y validacion externa muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/wrongnebula/forma-micro-models
- Repositorio del motor Forma: https://github.com/wrong-nebula/forma
