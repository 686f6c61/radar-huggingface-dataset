# orqan137/Kanana-OR137-Korean-Name-Masking-3B

## Resumen

Kanana-OR137-Korean-Name-Masking-3B es un modelo de etiquetado de tokens (token classification) especializado en detectar y enmascarar nombres de personas en texto en coreano, devolviendo los offsets de caracteres de cada span. Lo desarrolla el usuario orqan137 dentro de la serie OR137 Guard, y se construye como una adaptación LoRA de rango 16 y una cabeza BIO de 13 etiquetas sobre el backbone de texto de kakaocorp/kanana-2-3b-instruct (aproximadamente 3.200 millones de parámetros).

El modelo resuelve un problema concreto de privacidad: localizar nombres propios en coreano antes de indexar, almacenar o compartir documentos, y aplicar reglas separadas para correos electrónicos, teléfonos coreanos y cadenas que se parecen a números de registro residente con fechas válidas. Su relevancia radica en que combina un backbone instructivo grande con una adaptación de atención bidireccional explícita, lo que permite que cada carácter use contexto a izquierda y derecha, algo poco habitual en modelos de clasificación basados en decoders.

La evaluación publicada se limita a 4.999 frases de KLUE NER previamente observadas con coincidencia estricta de spans por carácter: precisión de nombres del 93,55 % y recall del 93,25 % por defecto, con un F1 de persona del 93,40 % y un 1,33 % de falsos positivos en frases sin nombres. Existe además un adaptador opcional `office` orientado a documentos sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone decoder Kanana 2 3B con atención bidireccional explícita, adaptador LoRA de rango 16 y cabeza BIO de 13 etiquetas |
| Parametros totales | 3.207.670.797 (incluye adaptador y cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la evaluación se realizó en BF16; el repositorio incluye un lock de CPU para inferencia local) |
| Idiomas soportados | Coreano (ko) |
| Licencia | kanana-open-license (licencia "other"; se aplica también la licencia del modelo base) |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Modelo base | kakaocorp/kanana-2-3b-instruct (revisión fijada 6a5d7889964c4c590299d16e309eabab1f73f8a9) |
| Dataset de entrenamiento | klue/klue (KLUE NER); el adaptador `office` añade townboy/korean-pii-dataset |
| Tamano del repositorio | 0,2 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto de Kanana 2 3B instruct y lo adapta mediante un LoRA de rango 16 junto con una cabeza de clasificación BIO de 13 etiquetas. La innovación técnica destacable es la atención bidireccional explícita: cada carácter puede atender tanto al contexto izquierdo como al derecho, lo que mejora la delimitación de spans de nombres en coreano frente a un decoder causal estándar. El autor indica explícitamente que se trata de una adaptación local del backbone instructivo y no de un sistema nativo de decisión de políticas de privacidad.

El entrenamiento principal utilizó 19.001 frases durante 2 épocas, con 1.188 pasos de optimizador y 27.034.125 parámetros actualizados. La selección de época se hizo únicamente sobre 2.000 frases de desarrollo, eligiéndose la época 2. El adaptador opcional `office` se entrenó adicionalmente con 1.800 ejemplos de KLUE NER y 3.000 de townboy/korean-pii-dataset, con LoRA 22-31, rango 16, learning rate 3e-5, umbral 0,64 y semilla 613. No se menciona RLHF ni DPO; el objetivo es supervisado de etiquetado de spans.

## Capacidades

- Detección y enmascarado de nombres de personas en texto coreano con devolución de offsets de caracteres.
- Clasificación BIO de spans con coincidencia estricta de límites de carácter.
- Reglas separadas para correos electrónicos, teléfonos coreanos y cadenas similares a números de registro residente con fechas válidas (excluidas de las métricas de nombres).
- Umbral configurable de persona (`--person-threshold 0.87` recomendado para reducir falsos positivos, a costa de perder más nombres).
- Adaptador opcional `office` para nombres en texto con formato de documento.
- Inferencia local con safetensors sin código remoto personalizado y sin peticiones de red con el texto del documento.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales; es un modelo de clasificación de tokens.

## Casos de uso

- Anonimización previa a la indexación en motores de búsqueda: el modelo localiza spans de nombres en coreano y devuelve offsets para sustituirlos por marcadores antes de almacenar el texto, reduciendo la exposición de datos personales en el índice.
- Cumplimiento de privacidad en atención al cliente: se aplica sobre transcripciones o solicitudes en coreano para enmascarar nombres antes de que el contenido llegue a sistemas de analítica o revisión humana.
- Preprocesado de documentos internos: con el adaptador `office`, se procesan documentos con formato administrativo para ocultar nombres de personas antes de compartirlos entre equipos.
- Filtrado de datos de entrenamiento: se ejecuta sobre corpus coreanos para eliminar o marcar nombres propios antes de usarlos en el entrenamiento de otros modelos, evitando memorización de PII.
- Enmascarado combinado de PII: junto con las reglas de correo, teléfono y número de registro residente, permite construir un pipeline de redacción básico para textos coreanos.
- Moderación y registro de auditoría: se integra en flujos que registran interacciones para auditoría, enmascarando nombres y contactos antes de persistir los logs.
- Evaluación de privacidad en conjuntos propios: el umbral configurable permite ajustar el equilibrio entre falsos positivos y nombres perdidos según la tolerancia del caso de uso.

## Benchmarks y rendimiento

Evaluación principal sobre 4.999 frases de KLUE NER previamente observadas, con coincidencia estricta de spans por carácter:

| Metrica | Valor por defecto |
|---|---|
| Precision de nombres | 93,55 % |
| Recall de nombres | 93,25 % |
| F1 de persona | 93,40 % |
| Falsos positivos en frases sin nombres | 1,33 % |

Comparativa del adaptador `office` sobre K-PII-Bench (test_track_a, PERSON, n = 1.024, inferencia BF16):

| Metrica | Default | `office` |
|---|---:|---:|
| F1 de span de persona (%) | 85,97 | 90,67 |
| Falsos positivos | 274 | 137 |
| Nombres perdidos | 162 | 142 |
| Documentos con todos los spans de nombre correctos | 749 | 850 |

En KLUE NER general (4.999 frases), el F1 de nombres del adaptador `office` baja de 93,27 a 93,13, por lo que el autor mantiene el modelo por defecto. Un bootstrap emparejado sobre 49 plantillas dio un intervalo del 95 % de +2,66 a +7,00 puntos para el cambio de F1 en documentos sintéticos.

## Requisitos de hardware

- El modelo cargado tiene 3.207.670.797 parámetros, por lo que es más pesado que las líneas base de encoder compactas.
- Se requiere descargar por separado el modelo base kakaocorp/kanana-2-3b-instruct; el repositorio del adaptador ocupa 0,2 GB.
- La evaluación se realizó en BF16; el repositorio proporciona un lock de CPU para Linux x86-64 y Python 3.12, lo que indica que la inferencia en CPU es viable aunque más lenta.
- VRAM estimada: no disponible de forma explícita; por el tamaño de parámetros, en BF16 rondaría los 6,4 GB solo de pesos, sin contar activaciones.
- GPU recomendadas: no disponibles en la información proporcionada.
- Opciones de despliegue: el autor indica que debe usarse el wrapper `kanana_privacy.py` incluido, ya que un pipeline genérico de token-classification no reproduce la codificación por carácter ni la adaptación de atención. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El propio autor señala que el modelo es más pesado que las líneas base de encoder compactas, pero no ofrece nombres ni métricas de esos modelos.

## Limitaciones y advertencias

- El alcance de evaluación es limitado: 4.999 frases de KLUE NER previamente observadas, no un conjunto ciego independiente.
- Riesgo de nombres perdidos: el propio autor recomienda revisar la salida antes de compartirla; con el umbral 0,87 se reducen falsos positivos pero se pierden más nombres.
- Solo soporta coreano; no hay capacidades multilingües declaradas.
- Las reglas de correo, teléfono y número de registro residente están separadas y no se incluyen en las métricas de nombres.
- El adaptador `office` empeora ligeramente el F1 general en KLUE (93,27 a 93,13) y se entrenó con plantillas compartidas con evaluaciones anteriores, lo que puede inflar su rendimiento en documentos sintéticos.
- Licencia kanana-open-license con restricciones propias y licencia del modelo base aplicable; es necesario conservar LICENSE y NOTICE de ambos. No se detallan aquí las condiciones de uso comercial.
- No es un sistema nativo de decisión de políticas de privacidad; no debe usarse como única capa de cumplimiento.
- Requiere el modelo base completo además del adaptador, lo que aumenta el coste de despliegue frente a un encoder pequeño.
- La inferencia en CPU puede variar respecto a los resultados en BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-OR137-Korean-Name-Masking-3B
- Perfil del autor: https://huggingface.co/orqan137
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- G01 AgentGuard: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B
- G02 URLGate: https://huggingface.co/orqan137/URLGate-Init-0.1-0.5M
- README en coreano: https://huggingface.co/orqan137/Kanana-OR137-Korean-Name-Masking-3B/blob/main/README_KO.md
- Reproduccion: https://huggingface.co/orqan137/Kanana-OR137-Korean-Name-Masking-3B/blob/main/REPRODUCTION.md
- Seguridad: https://huggingface.co/orqan137/Kanana-OR137-Korean-Name-Masking-3B/blob/main/SECURITY.md
- Benchmarks: https://huggingface.co/orqan137/Kanana-OR137-Korean-Name-Masking-3B/blob/main/benchmarks.json
- Dataset KLUE: https://huggingface.co/datasets/klue/klue
- Dataset korean-pii-dataset: https://huggingface.co/datasets/townboy/korean-pii-dataset
- Dataset K-PII-Bench: https://huggingface.co/datasets/woohyun212/k-pii-bench
