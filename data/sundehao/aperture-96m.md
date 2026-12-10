# SunDehao/aperture-96m

## Resumen

Aperture-96M v2 es un modelo de lenguaje de 95,1 millones de parámetros desarrollado por SunDehao y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un transformer con arquitectura de bucle (looped transformer) combinada con mezcla de expertos (MoE) y un mecanismo propietario de "cómputo elástico" que permite escalar dinámicamente el coste de inferencia a lo largo de tres ejes: ancho (número de expertos activos K), profundidad (número de bucles latentes L) y longitud de razonamiento (número de etiquetas think T).

El modelo se ha entrenado desde cero sobre 11.010 millones de tokens (84.000 pasos) en una TPU v5e-8 de Kaggle, sin contaminación de benchmarks según el autor. Su relevancia radica en que explora el paradigma de cómputo adaptativo en modelos por debajo de los 100 millones de parámetros, una franja poco atendida por la industria pero crítica para despliegues en dispositivos con recursos limitados.

La implementación está escrita en JAX y los pesos se distribuyen en formato safetensors junto con código personalizado (custom_code), lo que implica que la carga del modelo requiere confiar en el código del repositorio. El tamaño del repositorio (231,2 GB) es desproporcionado respecto al número de parámetros, lo que sugiere la inclusión de múltiples checkpoints, estados de optimizador u otros artefactos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con mixture-of-experts y cómputo elástico |
| Parametros totales | 95.108.608 |
| Parametros activos | Variable: el cómputo activo por token oscila entre 23,1M y 223,7M FLOPs según la configuración (K expertos activos, L bucles) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería JAX, requiere custom_code) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer con bucles latentes (looped transformer), en la que el mismo bloque de capas se reutiliza un número configurable de veces (L). Sobre esta base se añade una capa de mezcla de expertos (MoE) cuyo número de expertos activos (K) es ajustable en tiempo de inferencia. La combinación de ambos ejes da lugar a un espacio de configuraciones que van desde `(k=1, L=1)` hasta `(k=8, L=6)`, con un coste computacional por token que varía entre 23,1M y 223,7M FLOPs.

El tercer eje de elasticidad es la longitud de pensamiento (T), medida en etiquetas think, que permite al modelo generar cadenas de razonamiento explícitas antes de emitir la respuesta. El autor reporta además un modo "cascade" con escalado del 50 % y del 100 %, en el que el modelo decide dinámicamente cuánto cómputo asignar a cada token. El entrenamiento se realizó desde cero sobre 11.010 millones de tokens en 84.000 pasos sobre una TPU v5e-8, sin que se detallen la composición del dataset, el uso de RLHF/DPO ni la longitud de contexto durante el preentrenamiento.

## Capacidades

- Generación de texto y respuesta a preguntas de conocimiento general y científico (evaluado en ARC-Easy y SciQ).
- Razonamiento multi-paso con cadena de pensamiento explícita mediante etiquetas think (evaluado en grafos de 3 a 5 saltos con un 100 % de acierto en las configuraciones probadas).
- Seguimiento de estado (state tracking) en tareas secuenciales, evaluado con un conjunto de 400 ejemplos.
- Cómputo elástico: el mismo conjunto de pesos permite ajustar el coste de inferencia en tiempo de ejecución según la dificultad de la tarea.
- Modo cascade: asignación dinámica de cómputo por token con umbrales de escalado configurables.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Clasificación y respuesta a preguntas científicas en entornos educativos: el modelo obtiene un 58,10 % en SciQ cerrado y un 68,40 % con soporte documental, lo que lo hace utilizable como asistente de estudio con recuperación aumentada en asignaturas de ciencias.
- Razonamiento simbólico de pocos saltos: con un 100 % de acierto en grafos de 3 a 5 saltos usando cadenas de pensamiento explícitas, puede emplearse en tareas de planificación acotada, resolución de dependencias o verificación de hechos encadenados.
- Despliegue en dispositivos con recursos muy limitados: con 95,1M de parámetros y configuraciones de cómputo que arrancan en 23,1M FLOPs por token, es candidato para inferencia en CPU, microcontroladores de gama alta o navegadores mediante WebAssembly.
- Enrutamiento adaptativo en pipelines de producción: el modo cascade permite asignar cómputo mínimo a consultas triviales y escalar solo cuando la confianza cae por debajo de un umbral, reduciendo el coste medio por petición.
- Investigación en eficiencia computacional: sirve como banco de pruebas reproducible para estudiar el equilibrio entre ancho, profundidad y longitud de razonamiento en modelos sub-100M.
- Experimentación académica con JAX: al estar implementado en JAX y liberado bajo Apache 2.0, es adecuado para cursos y laboratorios que trabajen con TPU o aceleradores compatibles.
- Seguimiento de estado en diálogos multi-turno acotados: la tarea de state tracking (38-40 % de acierto) indica que puede usarse en agentes conversacionales simples donde el estado se mantiene explícito y estructurado.

## Benchmarks y rendimiento

| Configuración | FLOPs activos/token | ARC-Easy (N=2.376) | SciQ cerrado (N=1.000) | SciQ con soporte (N=1.000) | State Track (N=400) |
|---|---|---|---|---|---|
| Static (k=1, L=1) | 23,1M | 45,20 % | 55,00 % | 69,30 % | 38,00 % |
| Static (k=4, L=4) | 101,9M | 48,15 % | 58,60 % | 70,20 % | 39,75 % |
| Static (k=4, L=6) | 141,7M | 49,33 % | 58,00 % | 68,60 % | 40,00 % |
| Static (k=8, L=6) | 223,7M | 49,45 % | 57,80 % | 68,80 % | 40,50 % |
| Cascade (50 % escalate) | 85,5M / 84,1M / 86,5M / 44,0M | 48,61 % | 58,10 % | 68,40 % | 38,75 % |
| Cascade (100 % escalate) | 141,7M (36,3M ST) | 49,33 % | 58,00 % | 68,60 % | 39,25 % |

En razonamiento explícito con etiquetas think sobre grafos de 3 a 5 saltos (N=40), las configuraciones `(k=1, L=1)`, `(k=4, L=4)` y `(k=8, L=4)` alcanzan el 100 % de acierto. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 95,1M de parámetros, los pesos en FP32 ocupan aproximadamente 380 MB; en BF16, unos 190 MB; en int8, unos 95 MB. Estas cifras no incluyen el estado del optimizador ni artefactos adicionales del repositorio.
- GPU recomendadas: el modelo está implementado en JAX, por lo que el despliegue natural es sobre TPU (v5e-8 fue el hardware de entrenamiento) o GPU NVIDIA con soporte XLA (A100, H100, L4). Para inferencia en CPU no se requiere acelerador.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de VRAM libre (GTX 1650, RTX 3060, RTX 4090), siempre que se disponga del entorno JAX adecuado.
- Opciones de despliegue: al ser un modelo JAX con custom_code, no es compatible directamente con llama.cpp, Ollama, vLLM o TGI sin conversión previa. El despliegue requiere cargar el código personalizado del repositorio y ejecutar JAX (por ejemplo, con `jax.jit` sobre los pesos en safetensors).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Aperture-96M v2 | 95,1M | No disponible | Apache 2.0 | Safetensors (JAX) | Hugging Face |
| Modelos sub-100M comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma franja de parámetros con arquitectura de cómputo elástico en la documentación proporcionada.

## Limitaciones y advertencias

- El rendimiento absoluto es bajo: entre un 45 % y un 49 % en ARC-Easy y en torno al 58 % en SciQ cerrado, lo que limita su uso en tareas que requieran alta precisión.
- El seguimiento de estado (state tracking) se sitúa entre el 38 % y el 40,5 %, insuficiente para agentes conversacionales que necesiten mantener estado complejo a lo largo de muchos turnos.
- No se detalla la composición del dataset de entrenamiento, por lo que no es posible evaluar sesgos demográficos, lingüísticos o de dominio.
- Riesgo de alucinación: al ser un modelo pequeño entrenado sobre 11.010 millones de tokens, la probabilidad de generar contenido factualmente incorrecto es alta, especialmente fuera de los dominios evaluados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo requiere ejecutar código personalizado del repositorio, lo que introduce un riesgo de seguridad y mantenimiento en producción.
- El tamaño del repositorio (231,2 GB) frente a los 95,1M de parámetros sugiere la presencia de artefactos de entrenamiento voluminosos; conviene revisar qué se descarga antes de integrarlo en un pipeline.
- No hay información sobre longitud de contexto, idiomas soportados ni cuantizaciones disponibles, lo que dificulta planificar su integración en sistemas existentes.
- El modelo se creó el 30 de noviembre de 2026 y se actualizó el 8 de diciembre de 2026, con solo 30 descargas y 1 like: la comunidad de validación es prácticamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/SunDehao/aperture-96m
