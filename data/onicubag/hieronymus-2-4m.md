# onicubag/Hieronymus-2.4M

## Resumen

Hieronymus-2.4M es un modelo de lenguaje de muy pequeno tamano publicado por el usuario onicubag en Hugging Face. Se trata de una conversion a formato GGUF, con un parche adicional, del modelo original gorpix/Hieronymus-2.4M. El repositorio contiene unicamente los pesos convertidos, no una model card descriptiva del entrenamiento ni de las capacidades del modelo.

Por el nombre y el numero de parametros del Hub (5.382.468 parametros totales, lo que sugiere aproximadamente 2,4 millones de parametros activos o una nomenclatura comercial del autor), el modelo esta pensado para ejecutarse en entornos extremadamente limitados, como microcontroladores, sistemas embebidos o el runtime ligero picolm. Es relevante en el nicho de modelos ultraligeros para inferencia local en hardware minimo, aunque la informacion disponible sobre su entrenamiento, rendimiento y capacidades es practicamente inexistente.

La licencia es MIT y el repositorio ocupa 0,1 GB. No se dispone de datos sobre arquitectura, datos de entrenamiento, idiomas soportados ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 5.382.468 (metadatos del Hub); el nombre del modelo indica 2,4M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f32, f16, q8_0, q4_0 (segun la model card) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la informacion disponible. El nombre sugiere un modelo de tipo transformer de aproximadamente 2,4 millones de parametros, pero no hay confirmacion en la model card ni en los metadatos del Hub. Tampoco se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

La unica informacion tecnica disponible es el procedimiento de conversion a GGUF mediante el script `convert_hf_to_gguf.py`, con soporte para los tipos f32, f16, q8_0 y q4_0, y una mencion a un parche aplicado durante la conversion. El modelo esta destinado a ejecutarse con el runtime picolm, un proyecto de inferencia ultraligero.

## Capacidades

- Generacion de texto: capacidad basica esperable por su naturaleza de modelo de lenguaje, aunque no hay documentacion que la confirme.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Inferencia en microcontroladores y sistemas embebidos: el modelo, con aproximadamente 2,4 millones de parametros y cuantizacion q4_0, puede desplegarse en dispositivos con memoria muy limitada mediante el runtime picolm, que es el caso de uso explicitamente indicado por el autor.
- Pruebas de concepto de pipelines GGUF: sirve para validar flujos de conversion y carga de pesos GGUF en entornos de desarrollo sin necesidad de recursos de GPU.
- Educacion y experimentacion con modelos de lenguaje: su tamano minimo permite estudiar el comportamiento de un transformer pequeno en laboratorios o aulas con hardware basico.
- Prototipado de aplicaciones de texto en entornos sin GPU: al caber en memoria RAM convencional, puede integrarse en scripts de prueba de generacion de texto en CPU.
- Benchmarking de runtimes de inferencia ligera: util para medir latencia y consumo de memoria de motores como picolm o llama.cpp en hardware restringido.
- Demostraciones de despliegue local: permite mostrar el ciclo completo de conversion HF a GGUF y ejecucion offline en un portatil o placa embebida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en cuantizacion q4_0, dado el tamano de 2,4M parametros; en f32, aproximadamente 20 MB de pesos mas overhead del runtime.
- GPU recomendadas: no se requiere GPU; el modelo esta orientado a CPU y entornos embebidos.
- Cabe en GPU consumer: si, en cualquier GPU consumer, aunque su uso en GPU no aporta ventajas frente a CPU.
- Opciones de despliegue: picolm (runtime indicado por el autor), llama.cpp y cualquier motor compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes del modelo para establecer una comparativa rigurosa con alternativas de la misma categoria. Como referencia de modelos ultraligeros comparables por orden de magnitud:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hieronymus-2.4M | 5,38M (Hub) / 2,4M (nombre) | no disponible | MIT | GGUF en Hugging Face |
| Modelos tipo TinyStories (<10M) | 1M-10M | no disponible | variable | Hugging Face |
| Modelos de juguete tipo GPT-2 mini | <50M | 1024 (tipico) | variable | Hugging Face |

La comparativa detallada de rendimiento no es posible sin benchmarks publicados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; un modelo de este tamano entrenado con datos limitados tiende a presentar sesgos y errores gramaticales, pero no hay documentacion al respecto.
- Riesgo de alucinacion: alto y no cuantificado; no hay evaluaciones publicadas.
- Limitaciones de contexto o idioma: no disponible; no se especifican idiomas ni ventana de contexto.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificacion con atribucion, pero el modelo original procede de gorpix/Hieronymus-2.4M y conviene verificar la licencia de origen.
- Caveats para produccion: el repositorio es una conversion GGUF con parche, sin model card tecnica, sin benchmarks y con muy pocas descargas; no se recomienda su uso en produccion sin evaluacion propia.
- La discrepancia entre el nombre (2,4M) y los parametros del Hub (5,38M) no esta explicada en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onicubag/Hieronymus-2.4M
- Modelo original: https://huggingface.co/gorpix/Hieronymus-2.4M
- Runtime picolm: https://github.com/whoreson/picolm/
