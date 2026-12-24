# zeddius1983/GigaChat4-37B-A4B-loom

## Resumen
GigaChat4-37B-A4B-loom es un paquete de empaquetado para el runtime AMD Loom (proyecto hrx-system de ROCm) generado a partir del checkpoint GGUF cuantizado Q4_K_M del modelo GigaChat4-37B-A4B de ai-sage. No es un modelo nuevo ni un reentrenamiento: es una conversión del GGUF original a programas `.loom` y una tarjeta `model.json` que Loom puede servir directamente sobre la GPU integrada AMD Radeon 8060S del Ryzen AI Max+ 395 "Strix Halo".

El objetivo del paquete es ofrecer una alternativa de inferencia en hardware AMD consumer con el mismo GGUF sin modificar, compitiendo con llama.cpp ROCm y Vulkan en la misma máquina. El autor reporta mejoras de hasta un 72 % en decodificación con contexto largo (32k) y hasta un 697 % en prefill de 32k respecto al mejor llama.cpp, con soporte de API compatible con OpenAI, tool calling y modo de razonamiento opcional.

El modelo base es un mixture-of-experts de 37B de parámetros totales con unos 4B activos por token, soporte de contexto de 1.048.576 tokens y licencia MIT. Resulta relevante porque demuestra la viabilidad de servir modelos MoE de este tamaño sobre memoria unificada de 124 GiB en un mini-PC o nodo edge con GPU integrada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (detalles internos de capas no disponibles) |
| Parámetros totales | 37B (según nomenclatura del modelo base) |
| Parámetros activos | ~4B (según nomenclatura A4B) |
| Longitud de contexto | 1.048.576 tokens por petición (límite expuesto por Loom) |
| Tipos de cuantización | Q4_K_M (única incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento
El modelo base es un transformer con arquitectura mixture-of-experts de 37B de parámetros totales y aproximadamente 4B activos por token. Esta ficha no dispone de detalles sobre el número de expertos, capas, dimensión de atención ni presupuesto de entrenamiento del modelo original ai-sage. Tampoco consta si se aplicaron etapas de RLHF, DPO u otro alineamiento.

El paquete de este repositorio no modifica los pesos: toma el archivo `GigaChat4-37B-A4B-Q4_K_M.gguf` y genera kernels y descriptores para el runtime Loom, orientados a `gfx1151` (Strix Halo). Se documenta control de corrección frente al GGUF original con 107/107 pruebas unitarias de kernels superadas, lista dorada de tokens y top-5 log-probs idénticos a llama.cpp y comparación token a token sin divergencias relevantes. El servidor expone decodificación voraz (greedy) como único método de muestreo.

## Capacidades
- Generación de texto con API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento activado por defecto, desactivable con `chat_template_kwargs: {"enable_thinking": false}` (etiquetas think internas del plantilla).
- Tool calling y function calling con formato OpenAI (`tools` y `tool_calls`).
- Ventana de contexto por petición de 1.048.576 tokens.
- Concurrencia de hasta 4 peticiones simultáneas.
- Límite por defecto de 4.096 tokens de salida en el preset.
- No soporta entrada de imagen, audio ni salida de audio.
- Decodificación especulativa no aplicable en este paquete (el GGUF no incluye cabeza MTP ni se publica un drafter para este modelo exacto).
- Muestreo: solo greedy.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Asistente en nodo edge con GPU integrada AMD Strix Halo: el paquete permite servir un MoE de 37B en un equipo con 124 GiB de memoria unificada sin tarjeta dedicada, usando Loom sobre `gfx1151`.
- Procesamiento de documentos largos: el límite de 1.048.576 tokens por petición permite analizar contratos, informes o manuales extensos en una sola llamada, con métricas de prefill reportadas de 2.012 tokens/s a 32k.
- Backend compatible con OpenAI para prototipos: el endpoint `/v1/chat/completions` con tool calling permite enchufar el modelo a clientes y frameworks existentes sin adaptadores.
- Agentes con función calling: el soporte de `tools` y `tool_calls` habilita flujos de agentes multi-paso sobre la API estándar, útil en automatización local de tareas.
- Escenarios de razonamiento con traza: el modo thinking activado por defecto sirve para depuración, comparación de decisiones y tareas que requieren cadena de razonamiento; el conmutador permite desactivarlo en tiempos de respuesta más ajustados.
- Evaluación comparativa de runtimes AMD: al estar medido frente a llama.cpp ROCm y Vulkan en la misma máquina, es un caso de uso directo para comparativas de rendimiento en hardware Strix Halo.
- Servicio multiusuario ligero: la concurrencia de 4 peticiones y el agregado de 151,8 tokens/s en 4 flujos permiten atender un pequeño grupo interno.

## Benchmarks y rendimiento
No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K). Los datos disponibles son de rendimiento de inferencia del runtime Loom frente a llama.cpp ROCm en AMD Ryzen AI Max+ 395 (Radeon 8060S, `gfx1151`, 124 GiB RAM unificada, Ubuntu 24.04):

| Métrica | Loom | Margen vs mejor llama.cpp | % del roofline Loom |
|---|---|---|---|
| Decodificación, prompt corto (tok/s) | 73,0 | +58 % | 91 % |
| Decodificación con 2k de contexto (tok/s) | 65,8 | +53 % | 84 % |
| Decodificación con 32k de contexto (tok/s) | 63,1 | +72 % | 111 % ‡ |
| Prefill de 1k (tok/s) | 2.373,1 | +189 % | 46 % |
| Prefill de 2k (tok/s) | 2.515,9 | +267 % | 51 % |
| Prefill de 8k (tok/s) | 2.345,9 | +193 % | 58 % |
| Prefill de 16k (tok/s) | 2.217,8 | +392 % | 68 % |
| Prefill de 32k (tok/s) | 2.012,3 | +697 % | 86 % |
| 4 flujos, decodificación agregada (tok/s) | 151,8 | +80 % | 53 % |
| Decodificación especulativa | n/a | n/a | n/a |

Metodología: comparativa con llama.cpp ROCm `llamacpp-rocm/b7d68b6`, mismo GGUF, misma máquina y misma sesión, con argumentos `-ngl 99 -cram 0 -c 40960 -kvu -np 4`. Valores medianos de 2 sesiones. Loom se ejecutó con `completion_spin_ns=4294967295` y `--pool_backing=fixed`. Roofline estimado a 228 GB/s efectivos y 44 TFLOP/s sostenidos a 85 W. El valor marcado con ‡ supera el techo modelado, ya que el roofline es una estimación.

## Requisitos de hardware
- VRAM/RAM unificada: el paquete se ha medido en una máquina con 124 GiB de memoria unificada (Ryzen AI Max+ 395 / Radeon 8060S). El tamaño exacto del Q4_K_M no está detallado en la ficha.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (`gfx1151`) es el entorno de referencia; comportamiento en otras GPU AMD no está documentado.
- Consumer GPU: no se proporcionan datos sobre encaje en GPU dedicadas de consumo (RTX 4090, RX 7900 XTX, etc.).
- Despliegue: Loom (`loom-serve`, `hrx-loom[hf]==0.3.0`) o Lemonade (`lemonade pull zeddius1983/GigaChat4-37B-A4B-loom`).
- Latencia/throughput estimados: 73,0 tok/s de decodificación en prompt corto, 63,1 tok/s a 32k, 2.012–2.515 tok/s en prefill según longitud, 151,8 tok/s agregados con 4 flujos.
- Memoria: opciones `--pool_backing=fixed` reservan el pool al inicio; `completion_spin_ns=4294967295` activa espera activa en GPU usando CPU mientras hay trabajo en vuelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento / notas | Licencia |
|---|---|---|---|---|
| GigaChat4-37B-A4B-loom (este) | 37B totales, ~4B activos | 1.048.576 tokens | 73 tok/s decod. corto, 2.012–2.515 tok/s prefill en Strix Halo con Loom | MIT |
| GigaChat4-37B-A4B-GGUF (base, ai-sage) | 37B totales, ~4B activos | no disponible en la ficha | Mismo checkpoint Q4_K_M sin empaquetado Loom | no disponible |
| llama.cpp ROCm con el mismo GGUF | 37B totales, ~4B activos | 40.960 tokens en la configuración medida | Entre 42 % y 84 % por debajo de Loom según métrica | no disponible |
| GigaChat4-37B-A4B-loom gestionado por Lemonade | 37B totales, ~4B activos | igual que Loom | Mismo motor Loom con instalación simplificada | MIT |

No hay datos suficientes para comparar frente a otros MoE de tamaño similar en calidad de tarea.

## Limitaciones y advertencias
- Solo decodificación greedy: no hay soporte de muestreo (temperatura, top-p, etc.) en el servidor Loom descrito.
- Sin decodificación especulativa: no mejora la latencia con drafter porque el GGUF no incluye cabeza MTP.
- Concurrencia limitada a 4 peticiones simultáneas y salida máxima de 4.096 tokens por defecto.
- Contexto de 1.048.576 tokens expuesto por el runtime, pero sin datos de degradación de calidad a contextos extremos en el modelo base.
- Licencia MIT declarada en el paquete; la licencia del modelo base ai-sage/GigaChat4-37B-A4B-GGUF no está confirmada en la información disponible, conviene verificarla antes de uso comercial.
- Repositorio con 0 descargas y 0 likes y creado en 2026-12-24: ecosistema muy nuevo, sin validación externa de terceros.
- Rendimiento medido únicamente en Strix Halo con Loom 0.3.0; extrapolar a otras GPU AMD o versiones del runtime no está soportado por datos.
- El roofline reportado es una estimación y una de las métricas (32k decode) supera dicho techo, lo que indica incertidumbre en las cifras.
- Sin entrada de imagen ni audio.
- Idiomas soportados no documentados.
- Riesgo de alucinación: no hay datos de evaluación de calidad del modelo base en la información proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/zeddius1983/GigaChat4-37B-A4B-loom
- Modelo base (GGUF): https://huggingface.co/ai-sage/GigaChat4-37B-A4B-GGUF
- Runtime Loom (ROCm hrx-system): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Manifest de mediciones del repositorio: `info.json` (dentro del repositorio de Hugging Face)
