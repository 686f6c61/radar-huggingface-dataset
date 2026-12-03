# rebootx/Inkling-2-Mini-Uncensored-Q4NX

## Resumen

Inkling-2-Mini-Uncensored-Q4NX es una cuantización en formato Q4NX del checkpoint OpenUncensored/Inkling-2-Mini-Uncensored, publicada por el usuario rebootx para su ejecución en la NPU de AMD mediante el runtime FastFlowLM. El modelo original, Inkling 2 Mini, fue desarrollado por Thinking Machines Lab; la variante "Uncensored" procede de OpenUncensored y esta cuantización la realiza un tercero con el conversor oficial de AMD (commit `b5b7950`). El paquete está pensado para equipos con Ryzen AI, como el Framework Desktop, y no para GPU convencionales.

Se trata de un modelo multimodal de tipo image-text-to-text: acepta texto e imágenes estáticas y genera texto, con soporte adicional para chat solo de texto. El repositorio ocupa 17,3 GB y contiene dos ficheros de pesos: `model.q4nx` (16,6 GB de pesos de lenguaje) y `vision_weight.q4nx` (639 MB de pesos de visión en BF16). La licencia declarada es Apache 2.0, heredada del checkpoint fuente y del paquete FastFlowLM de referencia.

Su relevancia es acotada pero específica: es una de las pocas distribuciones Q4NX listas para usar de un modelo multimodal en NPU AMD, lo que evita al usuario tener que ejecutar el conversor. No obstante, el autor solo documenta pruebas básicas de chat y de descripción de imágenes en una única máquina, por lo que no debe considerarse un artefacto validado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; sin detalle de arquitectura en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4NX (pesos de lenguaje); vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX (`model.q4nx`, `vision_weight.q4nx`); requiere `config.json`, `tokenizer.json`, `tokenizer_config.json` y `chat_template.jinja` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, posible mezcla de expertos ni composicion del dataset). Lo unico documentado es que Inkling 2 Mini es un modelo multimodal de Thinking Machines Lab que procesa texto e imágenes, y que la variante Uncensored de OpenUncensored elimina o relaja los filtros de rechazo del modelo original. No se especifican tokens de entrenamiento, uso de RLHF/DPO ni innovaciones tecnicas concretas.

El trabajo tecnico de esta ficha se limita a la conversion: el autor aplicó el conversor Q4NX de FastFlowLM (revision `b5b7950`) sobre el checkpoint de OpenUncensored, generando 16,6 GB de pesos de lenguaje cuantizados y 639 MB de pesos de visión en BF16. El conversor comparó los 330 tensores de visión empaquetados con el checkpoint fuente y reportó cero elementos distintos, lo que da cierta garantia de fidelidad en la rama visual. La configuracion de runtime, el tokenizer y la plantilla de chat provienen del paquete FastFlowLM/Inkling-2-Mini-NPU2.

## Capacidades

- Generacion de texto conversacional multi-turno, con pruebas basicas documentadas por el autor.
- Comprension de imágenes estáticas: el autor verificó la identificacion de circulos rojos y azules en dos imágenes distintas con el mismo prompt.
- Respuesta a preguntas sobre imágenes enviadas como `image_url` en base64 mediante la API compatible con OpenAI de FastFlowLM.
- Chat solo de texto, sin necesidad de adjuntar imagen.
- Modo "uncensored": el checkpoint fuente relaja los rechazos del modelo original (sin detalle tecnico de como se logra).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no documenta idiomas soportados.
- Capacidades de audio o modo thinking explicito: no disponibles.

## Casos de uso

- Asistente local en Framework Desktop: el paquete esta disenado para ejecutarse en la NPU AMD de este equipo mediante `flm serve --model-dir ... --family inkling-2 --xclbin-folder Inkling-2-Mini-NPU2`, ofreciendo un asistente conversacional privado sin GPU dedicada.
- Descripcion y clasificacion de imágenes en local: enviando la imagen como parte `image_url` en base64, el modelo responde preguntas sobre su contenido; util para etiquetado o inspeccion visual sin enviar datos a la nube.
- Prototipado de aplicaciones multimodales con API OpenAI: al exponer un endpoint compatible en `http://127.0.0.1:52625/v1`, se puede integrar con el cliente oficial de OpenAI y cambiar de proveedor sin reescribir codigo.
- Evaluacion de la NPU Ryzen AI como plataforma de inferencia: sirve para medir latencia y viabilidad de cargas multimodales en NPU frente a GPU, en un entorno controlado.
- Chat sin filtros para investigacion: la variante Uncensored permite estudiar el comportamiento del modelo ante prompts que el original rechazaria, en un contexto de laboratorio y con supervision.
- Pruebas de pipeline de cuantizacion Q4NX: el paquete y el conversor publicados sirven como referencia para convertir otros checkpoints al formato Q4NX y validar la fidelidad de tensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta pruebas cualitativas: un saludo inicial, una conversacion corta multi-turno y tres peticiones con imagen (una de texto y dos visuales), todas con `finish_reason: stop`. No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput medidos.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo se ejecuta en la NPU AMD, no en GPU. El paquete completo ocupa 17,25 GB en disco (16,6 GB de lenguaje + 639 MB de vision).
- Hardware objetivo: equipos con NPU Ryzen AI, probado por el autor en un Framework Desktop.
- GPU convencionales (A100, H100, RTX 4090): no soportadas por este formato; el runtime FastFlowLM y los kernels `Inkling-2-Mini-NPU2` son especificos de NPU AMD.
- Despliegue: FastFlowLM con soporte de `--model-dir` y los kernels `Inkling-2-Mini-NPU2`; servidor compatible con OpenAI en el puerto 52625 por defecto. vLLM, llama.cpp, Ollama y TGI no son aplicables a este formato.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos comparables, y la comparacion con el modelo base (Inkling-2-Mini-Uncensored en su formato original) se limita a que este es una conversion Q4NX del mismo, sin cifras de calidad o velocidad relativas.

## Limitaciones y advertencias

- Validacion muy limitada: las pruebas del autor son un saludo, una conversacion corta y tres peticiones con imagen en una sola maquina; no hay evaluacion sistematica de calidad.
- Dependencia de hardware concreto: solo funciona en NPU AMD con FastFlowLM y los kernels `Inkling-2-Mini-NPU2`; no es portable a GPU ni a otros runtimes.
- Naturaleza "uncensored": el checkpoint fuente relaja los rechazos, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado; requiere supervision y filtros externos en cualquier uso real.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks, no se puede estimar la fiabilidad factual.
- Idiomas y contexto: no documentados; no se debe asumir soporte multilingue ni una ventana de contexto concreta.
- Licencia Apache 2.0: permite uso comercial, pero el autor de esta cuantizacion no ofrece garantias y la responsabilidad sobre el contenido generado recae en el desplegador.
- Trazabilidad: es una cuantizacion de terceros sobre una variante de terceros sobre un modelo original; conviene verificar el checkpoint fuente si se necesita reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rebootx/Inkling-2-Mini-Uncensored-Q4NX
- Revision solo texto anterior: https://huggingface.co/rebootx/Inkling-2-Mini-Uncensored-Q4NX/tree/28e75793877a4a967f44de08284d8f902afb3a79
- Checkpoint fuente (OpenUncensored): https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo original (Thinking Machines Lab): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Conversor independiente: https://github.com/rebooting/fastflowlm-q4nx-converter
- Conversor upstream FastFlowLM (revision probada): https://github.com/ROCm/FastFlowLM/tree/b5b7950ddfcfa29a73a7285534de5d4ba0caee5f/flm-dev-kit/FLM_Q4NX_Converter
- Paquete FastFlowLM Inkling: https://huggingface.co/FastFlowLM/Inkling-2-Mini-NPU2
- Notas de conversion y pruebas: https://gist.github.com/rebooting/1881f930e980c631cc31b4cb0818c30c
