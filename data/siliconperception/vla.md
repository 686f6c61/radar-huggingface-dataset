# siliconperception/vla

## Resumen

VLA (ConvDelta, bytes) es un modelo de lenguaje a nivel de byte desarrollado por siliconperception. Se trata de una arquitectura recurrente basada en convoluciones sobre una rejilla de 9 × 9, con memoria asociativa de tamaño fijo escrita mediante la regla delta con puerta (gated delta rule) y sin codificación posicional. El modelo no utiliza tokenizador: lee y escribe bytes UTF-8, un byte por paso, y su estado (5,4 M de valores) no crece con la longitud de la secuencia.

Con 23,9 M de parámetros entrenados desde cero en una única GPU de consumo (NVIDIA RTX 4090), el modelo se presenta como el núcleo entrenado en texto de un diseño visión-lenguaje-acción orientado a robótica autónoma con latencia determinista. Su relevancia actual radica en su enfoque de eficiencia extrema: al eliminar el tokenizador, las tablas de embeddings y la memoria externa, todos los pesos pueden residir en SRAM en chip, lo que apunta a despliegues embebidos con presupuestos de potencia reducidos. El entrenamiento sigue en curso (release v791, paso 18.000.000).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente con convoluciones (ConvDelta) sobre rejilla 9 × 9, 4 bloques residuales, memoria asociativa por regla delta con puerta |
| Parametros totales | 23,9 M (24.041.404 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (estado fijo de 5.388.768 valores; el modelo procesa un byte por paso sin ventana de contexto explicita) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo procesa un byte por paso: la entrada es el byte actual en codificacion one-hot sobre 256 valores, copiado a las 81 posiciones de la rejilla y mezclado mediante una convolucion 1 × 1 (256 → 256), lo que equivale a un embedding de byte aprendido. Le siguen cuatro bloques residuales ConvDelta de 256 canales. Cada bloque incluye nueve capas de convolucion 3 × 3 con ReLU (sin normalizacion en ningun punto del modelo), una convolucion 1 × 1 alrededor de un skip, proyecciones 1 × 1 para q, k, v (con una convolucion depthwise causal 3 × 3 sobre los ultimos 4 pasos), y una memoria asociativa de 21 cabezas de 24 × 24 por posicion de rejilla, escrita con la regla delta con puerta y leida mediante una query. La salida es el promedio de la rejilla del ultimo bloque: esos 256 numeros son los logits del siguiente byte, sin capa de salida con pesos.

La memoria se actualiza segun M ← α M (I − β k kᵀ) + β v kᵀ y se lee como M q, con q y k de longitud unitaria. Cada cabeza tiene una ventana base aprendida w (inicializada a 1 paso, actualmente entre 0,52 y 12 pasos) que la entrada puede reducir a la mitad o estirar sin limite byte a byte. El estado completo (memorias mas un buffer de 3 pasos de sus entradas) ocupa 5.388.768 valores fijos. El computo es de aproximadamente 1,95 G de multiplicaciones-acumulaciones por paso, identico en cada paso.

El entrenamiento se realiza desde cero en una sola ejecucion (v791) con una unica arquitectura, sobre el dataset HuggingFaceFW/fineweb, acumulando 18.000.000 pasos, un byte por fila por paso, 16 filas por paso (288,0 M de bytes, 70.312 actualizaciones del optimizador). Cada fila entrena sobre ventanas de 256 pasos procesadas en paralelo mediante un scan paralelo por chunks exacto, con el estado propagandose entre ventanas y el gradiente detenido al inicio de cada ventana. El optimizador es SGD simple (la informacion disponible se interrumpe en este punto).

## Capacidades

- Generacion de texto a nivel de byte en ingles, sin tokenizador.
- Modelado de lenguaje autoregresivo con estado recurrente de tamano fijo.
- Memoria asociativa de ventana adaptativa por cabeza (0,52 a 12 pasos base, extensible sin limite por la entrada).
- Procesamiento de UTF-8 byte a byte, lo que permite manejar cualquier secuencia de bytes sin vocabulario predefinido.
- Capacidad de inicio de documento mediante el simbolo `<NUL>` como entrada (todo ceros).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de texto en dispositivos embebidos: el modelo cabe en SRAM en chip y su estado de tamano fijo permite un computo determinista por paso, adecuado para microcontroladores o SoC con presupuesto de potencia limitado.
- Investigacion en arquitecturas recurrentes sin tokenizador: sirve como banco de pruebas reproducible (entrenado en una RTX 4090) para estudiar reglas delta con puerta, memorias asociativas y convoluciones sobre rejilla.
- Prototipado de control de robots con latencia determinista: al procesar un byte por paso con coste constante (1,95 G MAC), encaja en bucles de control que requieren tiempos de respuesta predecibles.
- Experimentos de modelado de lenguaje a nivel de byte: permite comparar el rendimiento de modelos byte-level frente a modelos con tokenizador en tareas de generacion de texto en ingles.
- Base para extension multimodal: al ser el nucleo entrenado en texto de un diseno vision-lenguaje-accion, puede servir como componente linguistico en investigaciones de sistemas multimodales.
- Evaluacion de eficiencia energetica en inferencia: la ausencia de DRAM externa y de tablas de embeddings facilita estudios de consumo energetico por token generado en hardware embebido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,3 GB y los pesos son de 23,9 M de parametros, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo; el estado fijo de 5,4 M de valores anade un consumo de memoria constante independiente de la longitud generada.
- GPU recomendadas: el modelo fue entrenado en una NVIDIA RTX 4090; para inferencia es suficiente cualquier GPU con unos pocos GB de VRAM.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo.
- Opciones de despliegue: el modelo no es compatible con `transformers`; debe cargarse mediante el script `vla.py` del repositorio de GitHub (etiqueta v791 o posterior `main`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el computo es de aproximadamente 1,95 G de multiplicaciones-acumulaciones por byte generado, constante en cada paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLA (ConvDelta, bytes) | 23,9 M | Estado fijo (sin ventana explicita) | Recurrente convolucional byte-level con regla delta | MIT | Hugging Face + GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no hay evidencia de capacidades multilingues.
- El entrenamiento sigue en curso (paso 18.000.000, 288,0 M de bytes); los pesos, la model card y `metrics.json` se reemplazan periodicamente y no se conservan versiones anteriores.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad de generacion frente a modelos establecidos.
- Al operar a nivel de byte sin tokenizador, la generacion puede ser mas lenta por unidad de texto que modelos con vocabulario subword, aunque el coste por paso es constante.
- No es compatible con la libreria `transformers`; requiere el codigo del repositorio de GitHub para cargar los pesos.
- Riesgo de alucinacion no evaluado en la informacion disponible; al ser un modelo pequeno entrenado con 288 M de bytes, su cobertura factual es limitada.
- La licencia MIT permite uso comercial, pero el estado de entrenamiento incompleto y la ausencia de evaluaciones desaconsejan su uso en produccion sin validacion adicional.
- El estado recurrente de tamano fijo implica que la informacion de pasos muy lejanos se olvida segun las ventanas aprendidas por cabeza (0,52 a 12 pasos base), lo que limita la retencion de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/siliconperception/vla
- Repositorio GitHub: https://github.com/siliconperception/vla
- Codigo de la release v791: https://github.com/siliconperception/vla/tree/v791
- Especificacion funcional: https://github.com/siliconperception/vla/blob/v791/docs/spec/README.md
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Papers referenciados en los tags: arxiv:2412.06464, arxiv:2406.06484, arxiv:2102.11174, arxiv:2006.16236, arxiv:2405.21060, arxiv:1506.04214, arxiv:1512.03385, arxiv:1502.01852, arxiv:2212.14052, arxiv:2312.00752, arxiv:2103.00065, arxiv:2406.17557
