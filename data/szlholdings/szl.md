# SZLHOLDINGS/szl

## Resumen

SZLHOLDINGS/szl no es un modelo de inteligencia artificial, sino un repositorio de Hugging Face que actúa como puntero público a un paquete de PyPI llamado `szl` (versión verificada 0.1.9). El propio autor lo declara de forma explícita en la model card: "This Hugging Face repository is a public pointer to a PyPI package. It is not a trained model, and it does not contain weights, datasets, or an evaluation". No existe arquitectura, no hay parámetros, no hay ventana de contexto y no se ha publicado ninguna evaluación.

El paquete al que apunta se describe en PyPI como una "receipts layer for governed AI: khipu signing, the Kamachikuna constitution, provenance badges, and the two-axis Truth Router". Es decir, se trata de una capa de trazabilidad y gobernanza para sistemas de IA (firmas criptográficas de registros, insignias de procedencia y un enrutador de veracidad de dos ejes), no de un modelo generativo. Su relevancia actual es nula desde el punto de vista de la evaluación de modelos: la ficha se incluye para documentar que el artefacto no contiene pesos ni capacidades de inferencia.

La licencia declarada es Apache-2.0 y el requisito de Python indicado en PyPI es `>=3.10`. El repositorio fue creado y actualizado el 15 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un puntero a un paquete de PyPI) |
| Parametros totales | no disponible (sin pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento asociado. La model card indica literalmente que el repositorio "does not contain weights, datasets, or an evaluation" y que "No model weights are in this repository". No hay datos sobre tokens de entrenamiento, composición del dataset, RLHF, DPO ni ninguna innovación técnica de inferencia.

El contenido real del artefacto es un paquete Python instalable mediante `python -m pip install szl==0.1.9`, con requisito de Python `>=3.10`. Según la descripción de PyPI, el paquete implementa "khipu signing", una "Kamachikuna constitution", "provenance badges" y un "two-axis Truth Router". La model card advierte además que el código fuente listado en PyPI (`szl-holdings/szl-gpu-bridge` en GitHub) no es públicamente accesible: una petición anónima devuelve 404, por lo que el autor no lo enlaza como fuente pública.

## Capacidades

- El repositorio no ofrece capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No hay soporte de tool calling ni de function calling.
- No hay soporte de agentes ni de razonamiento multi-paso.
- No hay capacidades multilingües declaradas.
- No hay modo de pensamiento, visión, audio ni ninguna capacidad especial de inferencia.
- La única funcionalidad atribuida al paquete referenciado es de gobernanza y trazabilidad: firma de registros (khipu signing), insignias de procedencia y un enrutador de veracidad de dos ejes.

## Casos de uso

- Auditoría de procedencia en pipelines de IA: el paquete referenciado podría emplearse para firmar registros de decisiones y emitir insignias de procedencia, aunque el código fuente no es públicamente verificable.
- Trazabilidad de artefactos en entornos regulados: la propuesta de "receipts layer" encaja con requisitos de registro auditable, pero no hay evidencia pública de implementación ni de evaluación.
- Enrutado de consultas por veracidad: el "two-axis Truth Router" se describe como componente del paquete, sin documentación pública de su funcionamiento.
- Integración como dependencia Python en proyectos que requieran Python `>=3.10`: es el único uso verificable, la instalación del paquete desde PyPI.
- Evaluación de modelos: no aplica, al no existir pesos ni capacidades de inferencia.
- Generación de texto, código o atención al cliente: no aplica, el artefacto no es un modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card lo confirma de forma explícita: "No benchmark, download count, or production-readiness claim is made on this card".

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos ni modelo ejecutable.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica; el único despliegue posible es la instalación del paquete Python mediante `pip install szl==0.1.9`.
- Latencia y throughput: no disponibles; no hay inferencia que medir.

## Comparativa con modelos similares

No disponible. El artefacto no pertenece a ninguna categoría de modelo (LLM, VLM, MoE, SSM, etc.), por lo que no existe una comparativa técnica significativa con alternativas. La única comparación pertinente es de tipo documental: frente a repositorios de modelos reales, este carece de pesos, arquitectura, contexto y evaluación.

| Aspecto | SZLHOLDINGS/szl | Modelo LLM típico de Hugging Face |
|---|---|---|
| Contenido | Puntero a paquete PyPI | Pesos en safetensors/GGUF |
| Parámetros | no disponible | Declarados en la model card |
| Contexto | no disponible | Declarado (p. ej. 4K-128K) |
| Benchmarks | ninguno | MMLU, HumanEval, GSM8K, etc. |
| Licencia | Apache-2.0 | Variable |
| Inferencia | no aplica | vLLM, llama.cpp, TGI, Ollama |

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, datasets ni evaluación, según la propia model card.
- El código fuente enlazado desde PyPI (`szl-holdings/szl-gpu-bridge`) no es públicamente accesible (404 en petición anónima), lo que impide auditar el paquete.
- La model card advierte de que la página de Hugging Face "can lag a later release" respecto a PyPI; la versión verificada es 0.1.9.
- No se hace ninguna afirmación de disponibilidad para producción ni de recuento de descargas.
- La licencia Apache-2.0 permite uso comercial del paquete, pero no hay garantía de funcionamiento ni de soporte documentada.
- Riesgo de confusión: el repositorio puede aparecer en búsquedas de modelos y llevar a error a quien espere un LLM evaluable.
- Sesgos y alucinación: no aplica al no existir modelo generativo; sí aplica la advertencia sobre afirmaciones de gobernanza ("governed AI", "Truth Router") sin evidencia pública verificable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Proyecto en PyPI: https://pypi.org/project/szl/
- Fuente listada en PyPI (no accesible públicamente, devuelve 404): szl-holdings/szl-gpu-bridge en GitHub
