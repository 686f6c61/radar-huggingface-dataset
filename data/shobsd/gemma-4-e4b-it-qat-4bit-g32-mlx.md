# shobsd/gemma-4-E4B-it-qat-4bit-g32-mlx

## Resumen

`shobsd/gemma-4-E4B-it-qat-4bit-g32-mlx` es una conversión a formato MLX del modelo Gemma 4 E4B instructivo de Google, partiendo de los pesos con entrenamiento consciente de cuantización (QAT) publicados por Google en su variante q4_0 sin cuantizar. El autor, shobsd, aplica una cuantización afín de 4 bits con tamaño de grupo 32 y deja el resto de pesos sin modificar, generando un artefacto listo para ejecutarse en el framework MLX de Apple sobre hardware con memoria unificada.

El modelo resuelve un problema muy concreto: permitir la inferencia local y totalmente offline de un modelo de ~7.500 millones de parámetros en dispositivos Apple con 12 GB de memoria, en particular iPads. De hecho, esta build es exactamente la que usa una aplicación de estudio gratuita y offline sobre el Bhagavad Gita y los Upanishads como motor de generación de texto, ejecutándose íntegramente en el dispositivo.

Su relevancia actual es doble: por un lado, demuestra que la cadena QAT de Google más una conversión MLX permite llevar modelos de esta escala a hardware de consumo sin servidor; por otro, es un ejemplo de artefacto derivado publicado únicamente para que una aplicación pueda descargarlo tras la instalación, con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (familia Gemma 4, variante E4B instructiva); detalles internos no disponibles |
| Parametros totales | 7.518.069.034 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín, group size 32 (formato MLX); pesos base QAT q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su pertenencia a la familia Gemma 4 en su variante E4B instructiva. El dato técnico relevante es la cadena de cuantización: Google entrenó los pesos con quantization-aware training en configuración q4_0 y publicó una versión "unquantized" de esos pesos QAT; shobsd tomó esa revisión concreta (`476025a01dbf99361c062bbeca3d6a76bb4c4566`) y aplicó una cuantización afín de 4 bits con grupo de 32 en MLX, sin modificar ningún otro peso.

El resultado es un repositorio de 4,7 GB que empaqueta los 7.518 millones de parámetros en safetensors compatibles con MLX. No se dispone de información sobre volumen de tokens de entrenamiento, composición del dataset, ni sobre las fases de alineación (RLHF, DPO u otras) del modelo original; esos detalles corresponden a la model card de Google, no a esta conversión.

## Capacidades

- Generación de texto instructiva: al derivar de una variante `-it`, está orientado a seguir instrucciones y mantener conversaciones multi-turno.
- Ejecución local offline: el formato MLX permite inferencia sin conexión en dispositivos Apple con memoria unificada.
- Cuantización QAT preservada: al partir de pesos entrenados con QAT, la degradación por la cuantización a 4 bits debería ser menor que en una cuantización post-entrenamiento equivalente, aunque no se han publicado mediciones en esta ficha.
- Capacidades específicas del modelo base (código, matemáticas, tool calling, multilingüismo, visión) no disponibles en la información proporcionada.

## Casos de uso

- Aplicaciones de estudio religioso o filosófico offline: es el caso real documentado; el modelo actúa como generador de texto en una app sobre el Bhagavad Gita y los Upanishads que corre íntegramente en el iPad, sin red ni servidores.
- Asistentes personales sin conexión en iPad o Mac: cualquier app que necesite generación de texto privada, con los datos sin salir del dispositivo, puede empaquetar esta build de 4,7 GB y cargarla con MLX.
- Distribución de modelos dentro de apps iOS/iPadOS: el patrón de publicar el artefacto en Hugging Face para que la app lo descargue tras la instalación evita inflar el binario de la aplicación y permite actualizar el modelo por separado.
- Prototipado rápido en Apple Silicon: desarrolladores que quieran evaluar un modelo instructivo de ~7,5B en un Mac con MLX pueden cargar esta conversión directamente sin pasar por un pipeline de cuantización propio.
- Investigación sobre QAT y cuantización: sirve como referencia reproducible de cómo se traducen los pesos QAT q4_0 de Google a una cuantización afín de grupo 32 en MLX, útil para comparar estrategias de cuantización.
- Procesamiento de documentos privados en local: resumen o reescritura de textos sensibles (legales, médicos, personales) en un dispositivo Apple, aprovechando que no hay envío de datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 4,7 GB en disco; en memoria unificada se necesita espacio para los pesos (≈4,7 GB) más overhead de activaciones y caché KV, por lo que un dispositivo con 12 GB de memoria unificada es el objetivo declarado por el autor.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (serie M de Mac y chips de iPad); no aplica a GPU NVIDIA o AMD, ya que el formato es MLX.
- ¿Cabe en GPU de consumo? No en el sentido tradicional: requiere Apple Silicon. En Mac con 16 GB o más de memoria unificada debería haber margen; en iPads de 12 GB es la build de referencia.
- Opciones de despliegue: framework MLX (`ml-explore/mlx`); no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin reconversión de formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shobsd/gemma-4-E4B-it-qat-4bit-g32-mlx | 7.518.069.034 | no disponible | MLX safetensors 4-bit g32 | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B-it-qat-q4_0-unquantized (base) | no disponible | no disponible | safetensors sin cuantizar | Apache 2.0 | Hugging Face |
| Otras conversiones MLX de la familia Gemma 4 | no disponible | no disponible | MLX | Apache 2.0 (heredada) | no disponible |

La comparativa con alternativas de otros ecosistemas (llama.cpp GGUF, vLLM) no está disponible en la información proporcionada, y no se conocen datos de rendimiento comparado.

## Limitaciones y advertencias

- Es un artefacto derivado, no un modelo entrenado por el autor: cualquier limitación del modelo base (sesgos, alucinaciones, cobertura idiomática) se hereda sin cambios.
- La cuantización a 4 bits con grupo 32 puede introducir degradación adicional respecto a los pesos QAT originales; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- Dependencia exclusiva del ecosistema MLX y de hardware Apple Silicon: no es portable a otras plataformas sin reconversión.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni capacidades específicas (tool calling, visión), lo que dificulta validar su idoneidad para casos de uso distintos del documentado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base de Google y mantener la atribución a los autores originales, como indica la propia model card.
- Para producción: verificar el comportamiento del modelo en el dispositivo objetivo antes de desplegar, dado que no hay benchmarks publicados ni métricas de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shobsd/gemma-4-E4B-it-qat-4bit-g32-mlx
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Framework MLX: https://github.com/ml-explore/mlx
