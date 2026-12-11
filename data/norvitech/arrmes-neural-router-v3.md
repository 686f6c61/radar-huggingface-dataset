# NorviTech/arrmes-neural-router-v3

## Resumen

ArrmesNeuralRouterV3 es un clasificador de intenciones y extractor de argumentos tipados diseñado para enrutar llamadas a herramientas (tool calling) dentro del sistema ARRMES v1.7.2. Lo desarrolla NorviTech y se distribuye bajo licencia MIT. No es un modelo de lenguaje generativo: es un router determinista implementado en NumPy puro, con un MLP de n-gramas con hashing multi-cabeza, pensado para ejecutarse en CPU con latencias por debajo del milisegundo.

El modelo resuelve un problema muy concreto: dado un texto de entrada, decidir qué herramienta o intención corresponde y extraer los argumentos tipados necesarios para invocarla. Su relevancia radica en el rendimiento declarado sobre conjuntos de aceptación sellados (97,86 % de precisión exacta en positivos y 96,14 % en negativos duros sobre N=3.135) y en su huella mínima: 7,48 MiB comprimidos en `.npz` y 0,416 ms de latencia p50 en CPU Apple M4 Pro.

El alcance es deliberadamente acotado. Solo declara soporte de inglés, no genera texto libre y depende de la librería NumPy. Es una pieza de infraestructura para pipelines de agentes, no un modelo fundacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de n-gramas con hashing multi-cabeza (multi-head hashed n-gram MLP) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `.npz` comprimido de 7,48 MiB) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | NumPy `.npz` comprimido |

## Arquitectura y entrenamiento

La arquitectura combina un esquema de hashing de n-gramas con un perceptrón multicapa (MLP) de varias cabezas. El hashing de n-gramas permite representar texto sin un vocabulario explícito y mantener el modelo compacto, mientras que las cabezas separadas gestionan la clasificación de intención y la extracción de spans de argumentos tipados. La implementación es NumPy puro, con un backend de matrices basado en el módulo estándar `array` que no requiere extensiones en C.

El autor denomina a esta versión "v10 Temperature-Calibrated Release" y la vincula al contrato v3 de ARRMES v1.7.2. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se documenta una validación de determinismo: predicciones idénticas bit a bit (SHA-256 `f23e6de69333...`) en macOS ARM64, Linux x86_64 y Windows Server 2025 AMD64, incluido el backend sin extensiones en C.

## Capacidades

- Clasificación de intención para enrutamiento de llamadas a herramientas (tool calling).
- Extracción de spans de argumentos tipados a partir del texto de entrada.
- Discriminación de negativos duros (hard negatives) con 96,14 % de precisión exacta verificada en acceptance-v8.
- Predicciones deterministas y reproducibles entre plataformas (bit a bit).
- Ejecución en CPU con latencia sub-milisegundo en hardware de escritorio.
- No incluye generación de texto, razonamiento multi-paso, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Enrutamiento de intenciones en asistentes conversacionales: el router clasifica cada turno del usuario y decide qué herramienta invocar antes de pasar el control a un LLM generativo, reduciendo coste y latencia en la capa de decisión.
- Extracción de argumentos para APIs: a partir de una frase en inglés, extrae los spans tipados necesarios para construir la llamada (por ejemplo, parámetros de búsqueda o identificadores), lo que simplifica la integración con backends existentes.
- Filtro de seguridad y negativos duros: su 96,14 % en hard negatives permite descartar peticiones fuera de dominio antes de que lleguen a un modelo mayor, evitando invocaciones innecesarias.
- Despliegue en entornos con recursos limitados: con 7,48 MiB y NumPy puro, cabe en contenedores mínimos, funciones serverless o dispositivos edge sin GPU.
- Pipelines de agentes con requisitos de determinismo: la igualdad bit a bit entre plataformas facilita la reproducibilidad en pruebas de integración y auditoría.
- Preprocesado en sistemas de CI/CD: al ser una dependencia ligera y determinista, puede incorporarse a tests automatizados que validen el enrutamiento ante cambios en el catálogo de herramientas.
- Sustitución de clasificadores basados en LLM en rutas críticas de latencia: con 0,416 ms p50 en M4 Pro, es adecuado para decisiones por petición en servicios de alta concurrencia.

## Benchmarks y rendimiento

| Conjunto | Metrica | Resultado |
|---|---|---|
| acceptance-v8 (N=3.135) | Precisión exacta en positivos (verificada) | 97,86 % |
| acceptance-v8 (N=3.135) | Precisión exacta en positivos (Track A raw) | 97,57 % |
| acceptance-v8 (N=3.135) | Precisión en negativos duros (verificada) | 96,14 % |
| acceptance-v8 (N=3.135) | Precisión en negativos duros (Track A raw) | 95,10 % |
| acceptance-v7 (N=2.580) | Precisión en positivos | 100,00 % (1.380/1.380) |
| acceptance-v7 (N=2.580) | Precisión en negativos duros (contrato v3) | 100,00 % (1.200/1.200) |
| acceptance-v7 (N=2.580) | Precisión en negativos duros (solo contrato v2) | 99,58 % (1.195/1.200) |
| overnight-v1 (N=80) | Precisión exacta en fraseo abierto | 100,00 % |

| Plataforma | Latencia p50 |
|---|---|
| Apple M4 Pro (CPU) | 0,416 ms |
| AMD Ryzen 9 7950X3D (CPU) | 0,714 ms |
| Windows Server 2025 AMD64, stdlib puro | 4,48 ms (79,27 MiB PeakWorkingSetSize) |

No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta en CPU.
- Espacio en disco: 7,48 MiB comprimidos en `.npz`.
- GPU recomendadas: no aplica.
- Cabe en cualquier CPU consumer; validado en Apple M4 Pro, AMD Ryzen 9 7950X3D y Windows Server 2025 AMD64.
- Memoria en Windows Server 2025: 79,27 MiB de PeakWorkingSetSize con backend stdlib puro.
- Opciones de despliegue: cualquier entorno con Python y NumPy; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia: 0,416 ms p50 (M4 Pro), 0,714 ms p50 (Ryzen 9 7950X3D), 4,48 ms p50 (Windows Server 2025, stdlib puro). Throughput no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de enrutamiento de intenciones con hashing de n-gramas en la información proporcionada. La comparación con clasificadores basados en transformers (por ejemplo, modelos BERT pequeños ajustados para clasificación) no puede cuantificarse aquí porque no se han publicado métricas equivalentes en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Latencia |
|---|---|---|---|---|---|
| ArrmesNeuralRouterV3 | no disponible | no disponible | MIT | `.npz` (NumPy) | 0,416-4,48 ms p50 en CPU |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- No es un modelo generativo: no produce texto libre ni razonamiento multi-paso.
- El rendimiento declarado procede de conjuntos de aceptación propios (acceptance-v7, acceptance-v8, overnight-v1); no hay validación independiente publicada.
- El conjunto overnight-v1 es pequeño (N=80), por lo que su 100 % debe interpretarse con cautela.
- La dependencia de NumPy limita la portabilidad a entornos sin Python.
- El repo figura con 0,0 GB de tamaño y 0 descargas, lo que sugiere un artefacto reciente o poco difundido; conviene verificar la integridad de los pesos antes de usarlo en producción.
- No se documentan sesgos, tasas de alucinación ni análisis de robustez ante entradas adversarias.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte documentado.

## Enlaces

- [Hugging Face: NorviTech/arrmes-neural-router-v3](https://huggingface.co/NorviTech/arrmes-neural-router-v3)
