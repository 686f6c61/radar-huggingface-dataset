# zelusmeetai/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Q4_0-GGUF

## Resumen

Esta ficha describe una cuantizacion GGUF en formato Q4_0 del modelo HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive, publicada por el usuario zelusmeetai. No se trata de un modelo entrenado desde cero, sino de una conversion de pesos realizada con `llama-quantize` (release b13042 de llama.cpp) a partir del archivo Q8_0 del repositorio original. El objetivo declarado es disponer de un GGUF con todos los pesos de bloque en Q4_0 puro, requisito del backend Qualcomm Hexagon (NPU) de llama.cpp y de las pruebas de autodiagnostico en GPU del autor, ya que los GGUF publicados previamente mezclaban tipos de cuantizacion.

El modelo base tiene 4.205.751.296 parametros (aproximadamente 4,2 mil millones) y, segun su nombre, deriva de la familia Qwen3.5 con un ajuste orientado a eliminar el filtrado de contenido (uncensored) y un estilo de respuesta agresivo. La licencia declarada es Apache-2.0.

La relevancia de esta publicacion es acotada: se centra en la compatibilidad con inferencia en dispositivo (on-device) y en aceleradores NPU Hexagon, no en mejoras de calidad respecto al modelo original. El repositorio tiene 2,4 GB de tamano y, en el momento de la consulta, cero descargas y cero likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de la familia Qwen3.5; no se detalla en la informacion proporcionada) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (unico archivo publicado); el modelo base ofrece Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Q4_0.gguf`, 2.380.007.776 bytes) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por el nombre y la familia a la que pertenece, se trata presumiblemente de un transformer decoder-only de unos 4,2 mil millones de parametros, pero no se confirma el tipo de atencion, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF, DPO u otras etapas de alineacion. Tampoco se detalla el proceso de entrenamiento del ajuste "uncensored" ni del estilo "aggressive" que da nombre al modelo.

La innovacion tecnica documentada en esta publicacion es exclusivamente de cuantizacion: se genero un GGUF con todos los pesos de bloque en Q4_0 mediante `llama-quantize --allow-requantize --pure`, partiendo del Q8_0 del autor original (commit `c09cdbcdb1fefad6d335809d445621b5f5ba0c6e`). El motivo es que el backend Hexagon (NPU) de llama.cpp y las pruebas de autodiagnostico en GPU requieren bloques Q4_0 homogeneos, y los GGUF publicados anteriormente mezclaban tipos. El archivo resultante tiene SHA-256 `c8ea72e9fa747004cd9e528e902fc65e89058eee587458458d71a2e27c991e90`.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` y la categoria de pipeline indican uso orientado a dialogo.
- Compatibilidad con endpoints: incluye la etiqueta `endpoints_compatible`, lo que sugiere integracion con APIs de inferencia estandar.
- Inferencia on-device: disenado para ejecutarse en dispositivos con llama.cpp, incluido el backend NPU Hexagon de Qualcomm.
- Contenido sin filtrado: el ajuste "uncensored" del modelo base implica menor rechazo a peticiones que los modelos alineados convencionales, aunque no se documenta el alcance exacto.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en dispositivos moviles con NPU Qualcomm: el formato Q4_0 puro es requisito del backend Hexagon de llama.cpp, por lo que este GGUF permite desplegar el modelo en telefonos y tablets con Snapdragon que expongan dicha NPU, reduciendo el consumo energetico frente a la ejecucion en CPU.
- Pruebas de autodiagnostico en GPU: util para validar kernels y rutas de computo que esperan bloques Q4_0 homogeneos, al eliminar la variabilidad introducida por cuantizaciones mixtas.
- Prototipado de asistentes conversacionales locales: con 2,4 GB de pesos, el modelo cabe en equipos de gama media y permite iterar en el diseno de prompts y flujos de dialogo sin depender de servicios en la nube.
- Escenarios con requisitos de privacidad: al ejecutarse integramente en el dispositivo, los datos del usuario no salen del equipo, lo que encaja en aplicaciones sensibles donde no se permite el envio a APIs externas.
- Evaluacion comparativa de cuantizaciones: sirve como referencia Q4_0 pura frente a los GGUF mixtos del mismo modelo base para medir el impacto de la cuantizacion en calidad y velocidad.
- Investigacion sobre modelos sin filtrado: permite estudiar el comportamiento de un modelo "uncensored" en entornos controlados y aislados, con fines de analisis de sesgos y seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta el tamano del archivo (2.380.007.776 bytes) y su hash SHA-256; no incluye perplejidad, metricas de calidad ni medidas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GB solo para los pesos en Q4_0; con cache KV y overhead del runtime, el consumo real sera superior y depende de la longitud de contexto configurada (no documentada).
- GPU recomendadas: no se especifican. El caso de uso principal es la NPU Hexagon de Qualcomm; en GPU discreta cabe en tarjetas con 4 GB o mas de VRAM.
- GPU de consumo: si, cabe en la mayoria de GPU consumer actuales (por ejemplo, RTX 3050 en adelante) y en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (incluido el backend Hexagon), y por extension los runtimes compatibles con GGUF como Ollama o servidores basados en llama.cpp. vLLM y TGI no soportan GGUF de forma nativa en su configuracion habitual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| zelusmeetai/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Q4_0-GGUF | 4,2 B | no disponible | Q4_0 puro | apache-2.0 | Enfocado a NPU Hexagon y pruebas en GPU |
| HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive (Q8_0) | 4,2 B | no disponible | Q8_0 | apache-2.0 | Modelo base sin cuantizar a Q4_0; mayor precision y tamano |
| Modelos Qwen3 de ~4B (familia original) | ~4 B | no disponible | multiples | variable segun variante | Referencia de la familia, sin ajuste uncensored |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo base es "uncensored": puede producir contenido que los modelos alineados rechazan, con implicaciones legales y de seguridad en produccion.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de fidelidad; al ser un modelo de 4B, la tasa de errores facticos es previsiblemente alta.
- Contexto e idiomas: no se especifican la ventana de contexto ni los idiomas soportados, por lo que no se puede garantizar su comportamiento multilingue.
- Licencia: el repositorio original declara Apache-2.0 pero no incluye archivo LICENSE; esta publicacion anade el texto canonico de Apache-2.0. Conviene verificar la procedencia de los datos de entrenamiento antes de un uso comercial.
- Cuantizacion Q4_0: es una de las cuantizaciones de menor precision entre las habituales, con degradacion esperable frente a Q8_0 o FP16, especialmente en tareas de razonamiento y codigo.
- Madurez: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente.
- La model card no documenta el proceso de entrenamiento del ajuste "aggressive", por lo que el estilo de respuesta puede resultar impredecible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Q4_0-GGUF
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Texto de la licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
