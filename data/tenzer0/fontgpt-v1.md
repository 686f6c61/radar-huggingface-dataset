# tenzer0/fontgpt-v1

## Resumen

FontGPT v1 es un modelo autorregresivo decoder-only de 176 millones de parámetros desarrollado por el usuario tenzer0, especializado en la generación de glifos tipográficos. En lugar de tratar las fuentes como imágenes rasterizadas o como secuencias de comandos de curvas Bézier, el modelo representa cada contorno como un recorrido de pluma (pen walk) sobre una rejilla de 1/128 de em, comprimido mediante 512 fusiones BPE que dan lugar a un vocabulario de 526 tokens. Se distribuye en dos checkpoints: v1 (preentrenado) y v1 RL (v1 tras una etapa corta de GRPO con recompensas basadas en la forma renderizada).

El modelo resuelve un problema concreto dentro del diseño tipográfico asistido: dado un conjunto reducido de glifos de una fuente, continuar generando el resto de caracteres manteniendo el estilo. Cada secuencia de entrenamiento contiene hasta 16 glifos de una misma fuente, cada uno condicionado por su carácter, de modo que el modelo aprende coherencia estilística entre glifos. Es relevante para quienes trabajan en generación de tipografías, aumentación de fuentes incompletas o investigación en modelos generativos sobre dominios estructurados no textuales.

La arquitectura es un transformer estándar solo decoder, entrenado con aproximadamente 0,8 mil millones de tokens. La ventana de contexto no se especifica en la información disponible, aunque por el diseño de secuencias (hasta 16 glifos) es acotada. El repositorio ocupa 1,4 GB e incluye pesos en formato PyTorch (`.pt`), código de entrenamiento e inferencia, tokenizador BPE y bancos de glifos de ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autorregresivo |
| Parametros totales | 176 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencias de hasta 16 glifos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio tipografico, no linguistico) |
| Licencia | other |
| Formato de pesos | PyTorch `.pt` (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 176 M de parámetros que genera glifos como secuencias de movimientos de pluma sobre una rejilla de 1/128 de em. Los movimientos se tokenizan con 512 fusiones BPE aprendidas, produciendo un vocabulario de 526 tokens. Cada secuencia de entrenamiento agrupa hasta 16 glifos de una misma fuente, cada uno precedido por el token de su carácter, lo que permite al modelo condicionar la generación en el estilo de la fuente. El entrenamiento consumió aproximadamente 0,8 mil millones de tokens y la pérdida final en test fue de 1,608 nats por token sobre glifos retenidos de las fuentes de entrenamiento.

El checkpoint v1 RL se obtuvo aplicando GRPO sobre v1 con recompensas calculadas sobre la forma renderizada (IoU de forma, validez y legibilidad) y un ancla KL respecto a v1. La métrica "unseen-6" mide el coste en nats de dibujar un glifo de una fuente no vista tras mostrarle 6 glifos de esa fuente; descendió de 155,3 nats en el paso 1.500 a 135,4 al final del preentrenamiento. No se mencionan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de contornos de glifos como recorridos de pluma, exportables a SVG y PNG con relleno even-odd, unidades em y eje y hacia abajo.
- Continuación de estilo: dado el nombre de una fuente de entrenamiento (`--font`) o un banco de glifos (`.hand.parquet`), genera nuevos caracteres en ese estilo.
- Arranque de fuente nueva: con `--text` y sin condicionamiento, produce un conjunto de glifos con estilo coherente entre sí.
- Condicionamiento por glifos de referencia mediante `--prime`, que muestra los primeros `--n_prime` glifos (por defecto 6) del banco indicado.
- Control de muestreo: temperatura (por defecto 0,6), top-k, decodificación greedy y semilla.
- No lee ficheros TTF/OTF directamente; requiere el pipeline de datos del proyecto para convertir fuentes a bancos `.hand.parquet`, que no se incluye.
- No dispone de tool calling, capacidades de agente, visión, audio ni multilingüismo en el sentido habitual.

## Casos de uso

- Completar fuentes incompletas: dado un banco con los primeros glifos de una fuente, el modelo genera el resto de caracteres manteniendo el estilo, útil para recuperar alfabetos parciales o ampliar repertorios.
- Exploración de estilos tipográficos: generar variantes de un conjunto de glifos semilla para evaluar direcciones de diseño antes de dibujar los contornos definitivos.
- Aumentación de datos para entrenamiento de modelos de reconocimiento de fuentes: producir glifos sintéticos en estilos controlados para ampliar datasets.
- Investigación en generación de formas vectoriales: servir de base para estudiar tokenización de trazos, recompensas de forma y ajuste con GRPO en dominios estructurados.
- Prototipado rápido de logotipos y lettering: obtener SVG de glifos individuales que luego se refinan en herramientas vectoriales.
- Docencia y experimentación: el repositorio incluye código de entrenamiento e inferencia, lo que permite reproducir el pipeline y estudiar el efecto del RL sobre la diversidad y la validez de las muestras.
- Generación de glifos para scripts o símbolos personalizados: el condicionamiento por carácter permite definir alfabetos propios y generar sus formas de manera coherente.

## Benchmarks y rendimiento

Resultados publicados en la model card. La métrica principal es el IoU de forma estricto frente al glifo real; un dibujo que no termina puntúa 0.

| Metrica | v1 | v1 RL |
|---|---|---|
| Greedy (un dibujo) | 0,546 | 0,587 |
| Primero valido de 8 | 0,555 | 0,601 |
| Mas probable valido de 8 | 0,564 | 0,600 |
| Consenso de 8 | 0,600 | 0,618 |
| Mejor de 8 (techo) | 0,694 | 0,696 |
| Dibujos greedy sin fin (menor es mejor) | 11,7 % | 6,0 % |
| Diversidad entre 8 (1 - IoU medio por pares) | 0,416 | 0,284 |
| Unseen-6 (nats por glifo, menor es mejor) | 135,4 | 143,9 |

Evaluación sobre los primeros 16 tipos retenidos (familias nunca entrenadas), glifos alternos (1.439 glifos), mismas indicaciones (glifos de referencia H, o, a, g), temperatura 0,6 y 8 muestras por glifo. En FE64 (5.758 glifos de 64 fuentes retenidas), v1 dibuja 0,5216 en greedy y v1 RL 0,5497. Frente a v1.5, este último obtiene 0,5003 en greedy y 0,5109 con su decodificación mediana en FE64.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; con 176 M de parámetros en precisión completa, la inferencia cabe holgadamente en GPUs de consumo, aunque no se detalla el uso exacto.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que la generación es "mucho más rápida en GPU" que en CPU.
- CPU: aproximadamente 30 segundos por glifo en 4 núcleos, más tiempo cuando se usa priming.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño del modelo, aunque no se confirma en la documentación.
- Opciones de despliegue: el repositorio incluye `generate.py` como CLI de inferencia que carga los pesos `.pt` y escribe SVG y PNG. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se documenta el dato de CPU mencionado; no hay cifras de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FontGPT v1 | 176 M | no disponible (hasta 16 glifos por secuencia) | Pen walk sobre rejilla 1/128 em, BPE 526 | other | Hugging Face |
| FontGPT v1 RL | 176 M | no disponible | Igual que v1 tras GRPO | other | Hugging Face |
| FontGPT v1.5 | no disponible | no disponible | Versión posterior del mismo proyecto | other | Hugging Face |

No se dispone de información sobre otros modelos comparables de generación de glifos en la documentación proporcionada.

## Limitaciones y advertencias

- Los dibujos greedy no terminan en el 11,7 % de los glifos retenidos en el benchmark de v1 RL (6,0 % tras RL) y en 290 de los 5.758 glifos de FE64.
- Las curvas se representan como polilíneas, no como curvas suavizadas, lo que puede limitar la calidad tipográfica final.
- El modelo no lee TTF/OTF; convertir fuentes al formato `.hand.parquet` requiere el pipeline de datos del proyecto, que no se incluye en el repositorio.
- El RL reduce la variedad entre muestras (de 0,416 a 0,284) y empeora la pérdida en unseen-6 (de 135,4 a 143,9 nats), lo que indica menor capacidad de generalización a fuentes no vistas.
- La licencia es "other" y no se detallan sus términos; es necesario revisar las condiciones antes de cualquier uso comercial.
- No se documentan sesgos, idiomas ni riesgos de alucinación en el sentido textual, dado el dominio tipográfico del modelo.
- El tamaño del modelo y la ausencia de cuantizaciones publicadas limitan las opciones de despliegue a PyTorch y al CLI incluido.
- El rendimiento en CPU es lento (unos 30 segundos por glifo), lo que desaconseja su uso interactivo sin GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tenzer0/fontgpt-v1
- Model card de v1.5: https://huggingface.co/tenzer0/fontgpt-v1.5
