# skeggsguy/crystal-ball

## Resumen

crystal-ball no es un modelo de lenguaje propiamente dicho, sino un conjunto de archivos auxiliares ("guessers") para Flash-Next SSD, un fork de llama.cpp que transmite desde SSD los expertos de Qwen3.8-Flash-Next. Cada archivo contiene una capa lineal por capa del transformer que puntúa por anticipado los 512 expertos de una capa, de modo que el motor puede empezar a precargar los expertos con mayor probabilidad antes de que el router real los seleccione. El resultado es una reducción de fetches desperdiciados y un aumento del throughput de decodificación, sin alterar la salida del modelo.

El repositorio, publicado por el usuario skeggsguy, incluye dos ficheros GGUF: `c1-guesser.gguf` (predicción con dos capas de antelación, desde la capa n-2 hacia las capas 2-47) y `c1-guesser-gap1.gguf` (predicción con una capa de antelación, desde la capa n-1 hacia las capas 1-47). Ambos son capas lineales de 2560 a 512 con sesgo, en f16 para los pesos y f32 para el sesgo, inicializadas a partir del router del propio modelo para la capa que predicen.

Es relevante para quienes ejecutan Qwen3.8-Flash-Next en hardware con memoria limitada y descargan expertos desde SSD: los guessers mejoran la latencia efectiva sin requerir más VRAM ni cambiar el resultado generado. El tamaño total del repo es de 0,2 GB y el número de parámetros reportado en safetensors (61.627.904) corresponde a la suma de ambos ficheros de predicción, no a un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Capas lineales de predicción de expertos (2560 → 512 + bias) sobre un transformer MoE base (Qwen3.8-Flash-Next) |
| Parametros totales | 61.627.904 (suma de los dos ficheros de guessers; no es un modelo generativo) |
| Parametros activos | no disponible (el modelo base es MoE; los guessers no son MoE) |
| Longitud de contexto | no disponible (depende del modelo base Qwen3.8-Flash-Next) |
| Tipos de cuantizacion | Pesos f16, sesgo f32; formato GGUF |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Cada guesser es una única capa lineal por capa del modelo base: transformación de 2560 dimensiones de entrada a 512 dimensiones de salida (una por experto) más un sesgo. Los pesos se almacenan en f16 y el sesgo en f32. La inicialización parte del router del propio modelo para la capa que se predice, de modo que antes del entrenamiento el guesser reproduce exactamente la predicción ingenua que ya hace el motor. El entrenamiento ajusta esa capa para clasificar directamente los expertos de la capa siguiente a partir de la entrada de la capa actual.

Los datos de entrenamiento son las entradas del router registradas mientras el modelo base escribía respuestas a prompts de benchmark y de código/chat. El guesser de dos capas (`c1-guesser.gguf`) predice los expertos de la capa n+2 a partir de la capa n, con una confianza definida como `min(1, 10 * softmax(z))` y un umbral de corte de 0,2 configurable mediante `LLAMA_MOE_STREAM_LOOKAHEAD_CONF`. El guesser de una capa (`c1-guesser-gap1.gguf`) sustituye la heurística del motor que tomaba prestado el router de la capa siguiente y lo leía con la entrada de la capa actual. La innovación técnica es el prefetch especulativo de expertos MoE desde SSD: se anticipa qué expertos se van a necesitar para solapar la E/S con el cómputo, sin modificar qué expertos se usan finalmente.

## Capacidades

- Predicción anticipada de expertos MoE: puntúa los 512 expertos de una capa para que el motor Flash-Next SSD inicie la carga desde SSD antes de la selección real.
- Prefetch de dos capas de antelación (`c1-guesser.gguf`) y de una capa de antelación (`c1-guesser-gap1.gguf`).
- Compatibilidad exclusiva con Qwen3.8-Flash-Next (n_embd 2560, 512 expertos); el motor rechaza cualquier discrepancia de forma.
- No altera la salida del modelo: solo cambia qué expertos se precargan, nunca cuáles se usan.
- Integración con llama.cpp mediante el fork Flash-Next SSD y variables de entorno específicas (`LLAMA_MOE_STREAM_LOOKAHEAD_GUESSER`, `LLAMA_MOE_STREAM_GUESSER1`, `LLAMA_MOE_STREAM_LOOKAHEAD_CONF`, `LLAMA_MOE_STREAM_LOOKAHEAD_ALL`, `_DEPTH2`, `_KEEP`).
- No soporta tool calling, agentes, visión, audio ni generación de texto por sí mismo: es un componente de infraestructura de inferencia.

## Casos de uso

- Acelerar la decodificación de Qwen3.8-Flash-Next en equipos con VRAM limitada que descargan expertos desde SSD: los guessers reducen los fetches desperdiciados (unas 38 menos por token escrito con el fichero de una capa) y aumentan el throughput medido en un 4-8 %.
- Despliegue en estaciones de trabajo Apple Silicon: en un Mac mini M5 Pro de 64 GB con caché de 28 GiB y borrador MTP, el guesser de dos capas aporta +4,2 % en código (esfuerzo alto) y +8,2 % en chat (esfuerzo medio).
- Servicio de chat interactivo con contexto medio: el guesser de una capa añade +7,3 % en conversaciones de chat (esfuerzo medio) sobre la base ya con el fichero de dos capas activo.
- Generación de código en producción con esfuerzo alto: el guesser de una capa aporta +7,5 % en tareas de código, útil en pipelines que ya usan el fork Flash-Next SSD.
- Investigación sobre prefetch especulativo en MoE: los ficheros y las métricas de recall (67,2 % top-10 a dos capas; 72,6 % a una capa) sirven como referencia reproducible para estudiar el solapamiento de E/S y cómputo.
- Evaluación de políticas de caché y umbrales de confianza: permite experimentar con `LLAMA_MOE_STREAM_LOOKAHEAD_CONF` y la regla de retención (`_KEEP`) para ajustar el equilibrio entre ancho de banda de SSD y tasa de acierto.
- Despliegue en clústeres con almacenamiento NVMe compartido: al reducir el número de lecturas especulativas fallidas, disminuye la presión sobre el almacenamiento en entornos multiusuario.

## Benchmarks y rendimiento

| Metrica | c1-guesser.gguf (2 capas) | c1-guesser-gap1.gguf (1 capa) |
|---|---|---|
| Recall top-10 (capas 2-47 / 1-47) | 67,2 % en papers genéricos; 71-72 % en chat/código | 72,6 % en papers away frente a 65,0 % de la heurística prestada; 76,7 % frente a 60,8 % en chat/código/home |
| Mejora en código (esfuerzo alto) | +4,2 % | +7,5 % |
| Mejora en chat (esfuerzo medio) | +8,2 % | +7,3 % |
| Contexto | +6-11 % en papers hasta long; ~+1 % más allá de 100K tokens | no disponible |
| Capas con mejora | no disponible | 43 y 47 de 47 capas |

Medido en un Mac mini M5 Pro de 64 GB con caché de 28 GiB y borrador MTP, frente al mismo motor sin el fichero correspondiente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que los guessers no son un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: los guessers ocupan unos 120-123 MB por fichero (0,2 GB el repo completo); el consumo principal lo determina el modelo base Qwen3.8-Flash-Next.
- GPU recomendadas: no disponible para los guessers; el modelo base requiere hardware capaz de ejecutar llama.cpp con descarga de expertos desde SSD.
- Cabe en GPU consumer: sí, los ficheros de guessers caben en cualquier GPU; el modelo base depende de su cuantización y del esquema de streaming.
- Opciones de despliegue: exclusivamente el fork Flash-Next SSD de llama.cpp (versiones de motor b4745dbc3 o posterior para el guesser de dos capas, a5290c843 o posterior para el de una capa). No es compatible con vLLM, TGI, Ollama estándar ni llama.cpp upstream.
- Latencia y throughput: en Mac mini M5 Pro 64 GB, +4,2 % a +8,2 % de velocidad de escritura según escenario; el resto de cifras de latencia absoluta no está disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| crystal-ball (c1-guesser) | Guessers de prefetch para Qwen3.8-Flash-Next | 61,6 M (dos ficheros) | no disponible | no disponible | Hugging Face, 129 descargas |
| Heurística integrada del motor (router prestado) | Predicción de una capa sin entrenamiento | no aplica | no disponible | la del fork Flash-Next SSD | Incluida en el motor |
| Guessers genéricos de MoE (p. ej. en sistemas de prefetch) | Componentes de predicción de expertos | no disponible | no disponible | no disponible | no disponible |

No se conocen alternativas públicas directamente comparables en la información disponible; la comparación más cercana es la heurística propia del motor, que el guesser de una capa supera en recall (72,6 % frente a 65,0 % en papers away) y en 43 de 47 capas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde a prompts por sí mismo.
- Solo válido para Qwen3.8-Flash-Next con n_embd 2560 y 512 expertos; el motor rechaza cualquier otra forma.
- Requiere el fork Flash-Next SSD de llama.cpp en versiones concretas; no funciona con llama.cpp upstream ni con otros motores.
- La licencia no está declarada en la información disponible, lo que impide confirmar condiciones de uso comercial.
- El rendimiento depende del hardware y del patrón de prompts: la mejora cae a ~+1 % más allá de 100K tokens de contexto en el guesser de dos capas.
- El recall no es perfecto (67,2 % a dos capas, 72,6 % a una capa), por lo que siguen produciéndose fetches especulativos fallidos.
- Los datos de rendimiento proceden de un único entorno (Mac mini M5 Pro 64 GB) y de un número limitado de conversaciones (12 por escenario en el guesser de una capa); no hay validación independiente.
- No se han publicado sesgos ni evaluaciones de alucinación, ya que el componente no genera contenido; cualquier sesgo proviene del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/skeggsguy/crystal-ball
- Repositorio del fork Flash-Next SSD: https://github.com/skeggsguy/Flash-next-ssd
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-UD-Q4_K_XL
