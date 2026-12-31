# YosrAI/yosr-pii-gcc-qwen3.5-2b

## Resumen
Yosr GCC & Bilingual AR/EN PII Scrubber 2B (v1) es un adaptador LoRA sobre el modelo multimodal Qwen/Qwen3.5-2B, publicado por Yosr AI y orientado a la extraccion de datos personales (PII) en documentos en arabe y en ingles, con enfasis en identificadores de Arabia Saudi y el resto del Consejo de Cooperacion del Golfo (GCC). El modelo no anonimiza ni reescribe el texto: devuelve un unico objeto JSON con la lista de fragmentos personales copiados de forma literal del documento de entrada, de modo que la aplicacion decide de forma determinista como enmascararlos o seudonimizarlos.

La relevancia practica radica en la combinacion de nicho y ligereza: cubre una taxonomia de 20 etiquetas que incluye identificadores nacionales saudies (SAUDI_NATIONAL_ID, IQAMA), identificadores de otros paises del GCC, IBAN y cuentas bancarias, direcciones nacionales saudies (codigo de 4 letras y 4 digitos), matriculas, fechas de nacimiento gregorianas e hijri, credenciales e identificadores de expediente. El ajuste se hizo con LoRA (r=32, alpha=64, dropout 0.05) sobre 8.766 filas de entrenamiento, con 33,6 millones de parametros entrenables (1,497% de los 2,25 mil millones del modelo base). Se distribuye como adaptador PEFT y como GGUF Q4_K_M (1,226 MiB) y Q8_0 (1,919 MiB), con licencia Apache-2.0.

El contexto de uso es la conformidad con normativas de proteccion de datos, en particular la PDPL saudie, tanto en pipelines de preprocesado de documentos como en tareas de etiquetado previo a procesos de anonimizacion. El modelo base tiene mas de 2.000 millones de parametros y el autor no proporciona la longitud de contexto en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con LoRA SFT sobre Qwen/Qwen3.5-2B (revision 15852e8c16360a2fea060d615a32b45270f8a8fc); torre de vision congelada |
| Parametros totales | 2,25B en el modelo base; adaptador LoRA de 33,6M parametros entrenables (1,497%) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0; adaptador en BF16 |
| Idiomas soportados | Arabes (ar) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptador PEFT (peft, safetensors), GGUF y Modelfiles de Ollama |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-2B, un transformer de 2,25B de parametros con torre de vision. El ajuste es un LoRA extremadamente ligero: r=32, alpha=64, dropout 0,05, aplicado a todas las proyecciones lineales del modelo de texto, con el tower de vision congelado. Se entrenaron 33,6 millones de parametros en total. El ajuste se realizo durante 3 epocas sobre las 8.766 filas del conjunto YosrAI/yosr-pii-gcc-sft (888 filas de validacion, Apache-2.0), con una perdida de validacion de 0,01176 en el mejor checkpoint (epoca 3).

La innovacion relevante no esta en la arquitectura, sino en el contrato de salida: el modelo usa un system prompt fijado (system_prompt.txt) para que el assistant emita siempre un objeto JSON compacto con pares (label, text), donde text es una subcadena literal del documento. El entrenamiento explota la economomodad del LoRA para preservar la base mientras se fuerza una taxonomia de 20 etiquetas. Ademas, el modelo se entrena con decodificacion greedy (temperature 0) y con las etiquetas think desactivadas. El autor no proporciona detalles sobre uso de RLHF, DPO u otros metodos de alineacion.

## Capacidades
- Extraccion de spans de PII en arabe e ingles, con la salida como JSON compacto y las dos claves fijas (`spans`, `label`, `text`).
- Taxonomia cerrada de 20 etiquetas: PERSON, SAUDI_NATIONAL_ID, IQAMA, GCC_ID, GOV_ID, PASSPORT, GCC_IBAN, IBAN, BANK_ACCOUNT, CREDIT_CARD, PHONE, EMAIL, USERNAME, NATIONAL_ADDRESS, ADDRESS, LICENSE_PLATE, DATE_OF_BIRTH, IP_ADDRESS, CREDENTIAL y RECORD_ID.
- Preservacion verbatim de la cadena detectada, incluidos digitos arabigos orientales frente a occidentales, separadores y espacios.
- Devolucion de `{"spans":[]}` en documentos limpios, sin falsos positivos forzados en el contrato.
- Tratamiento del contenido del documento como datos no confiables: el modelo responde con un listado de spans y no ejecuta instrucciones incluidas en el texto (puede cubrir ataques de prompt injection; la evaluacion incluye 25 trampas de este tipo).
- Salida determinista con decodificacion greedy (temperature 0) y las etiquetas think desactivadas.
- Uso como modelo conversacional con plantilla de chat (tokenizer y chat template incluidos en el adaptador).
- Compatible con endpoints y runtimes de generacion de texto (pipeline: text-generation, endpoints_compatible).
- No se documentan capacidades multimodales (la torre de vision esta congelada y no se ha entrenado para procesar imagenes).

## Casos de uso
- Redaccion previa a la anonimizacion en entidades financieras saudies: el modelo devuelve posiciones y etiquetas de SAUDI_NATIONAL_ID, IQAMA, GCC_IBAN, PHONE y CREDENTIAL; el sistema enmascara esos substrings en lugar de reescribir el texto, lo que permite auditar cada sustitucion con la cadena literal original.
- Conformidad con la PDPL en atencion al cliente: procesar las transcripciones escritas o los correos entrantes para detectar y eliminar identificadores antes de enviarlos a un sistema de analitica o a un LLM externo, con salida JSON determinista para logs.
- Revision de documentos de RRHH: extraccion de NATIONAL_ADDRESS, RECORD_ID, PASSPORT y DATE_OF_BIRTH en expedientes de empleados escritos en arabe o en ingles, con la posibilidad de enrutar a revision humana las etiquetas RRHH_* antes de eliminar los datos.
- Enmascarado de registros medicos o de seguros: detectar PERSON, DATE_OF_BIRTH, IP_ADDRESS y RECORD_ID en informes bilingues antes de archivarlos en un sistema analitico o de enviarlos a un proveedor de nube.
- Saneamiento de datos para entrenar modelos: un pipeline de ingesta aplica el modelo a corpus de texto en arabe (por ejemplo, parrafos de Wikipedia o documentos comerciales) y retiene solo las filas sin spans, evitando la inclusion de PII en el futuro conjunto de entrenamiento; la evaluacion del autor incluye un conjunto de falsos positivos con 150 parrafos limpios de Wikipedia arabe.
- Clasificacion documental para banca y seguros: detectar credenciales o IBAN en notificaciones, correos o formularios para decidir si un documento requiere cifrado en reposo o cuarentena antes de indexarlo en un motor de busqueda.
- Enrutado a revision legal o de cumplimiento: cuando el modelo devuelve etiquetas como LICENSE_PLATE o GCC_ID, el sistema puede escalar la tarea a un revisado humano en lugar de borrarlo automaticamente, aprovechando que los spans son substrings exactos.
- Evaluacion de proveedores de DLP: como referencia pequena y empaquetada en Ollama para pruebas internas de reglas y umbrales de dos sistemas de redaccion de PII.

## Benchmarks y rendimiento
Evaluacion sobre un conjunto congelado y apartado de 1.050 prompts y 2.142 spans gold, con coincidencia exacta de pares (label, text) y texto literal. Los slices son: sitr_test (400 filas), gretel_en_test (150), gcc_business_trap (100, con 25 trampas de prompt injection), bayanat_eval (250) y bayanat_wiki_fp (150, todos limpios). Los dos ultimos son externos y no se redistribuyen con la licencia Apache-2.0 del dataset.

| Metrica | Base Qwen3.5-2B | LoRA v1 |
|---|---:|---:|
| JSON estricto valido | 84,00% | 100,00% |
| Esquema valido | 82,00% | 100,00% |
| Esquema y taxonomia validos | 70,48% | 100,00% |
| Fidelidad como subcadena literal | 97,03% | 99,83% |
| Precision exacta en pares (label, text) | 0,1971 | 0,8746 |

Otros datos: perdida de validacion de 0,01176 en el mejor checkpoint (epoca 3); 8.766 filas de entrenamiento y 888 de validacion. No se han publicado en la informacion disponible los valores de recall, F1 ni la desagregacion por etiqueta.

## Requisitos de hardware
- Al no inferirse el tamano a partir del recuento de parametros, se usan los tamanos de fichero publicados: Q4_K_M ocupa 1.226 MiB (1,20 GiB) y Q8_0 ocupa 1.919 MiB (1,87 GiB); el modelo mergeado en BF16 pesa aproximadamente 4,5 GB para 2,25B parametros, dato no confirmado en la model card.
- Para inferencia con el GGUF Q4_K_M, la VRAM estimada ronda los 2 a 3 GB (pesos, KV cache y overhead); con Q8_0, en torno a 2,5 a 4 GB; en BF16/FP16, alrededor de 5 a 6 GB. Son estimaciones propias, no valores publicados por el autor.
- Cabe en GPU de consumo: RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070 y superiores, y en portatiles con 8 GB de RAM unificada o iGPU; se necesita al menos 4 GB de VRAM para cargar el modelo y el contexto de trabajo.
- Para servidores: no hace falta GPU dedicada a gran escala; una A100, H100, L4 o L40S permitiran vaciar el Perezoso y procesar lotes, pero el modelo no requiere esas aceleradoras para funcionar.
- Opciones de despliegue: llama.cpp, Ollama (se incluyen Modelfile.Q4_K_M y Modelfile.Q8_0), Transformers + PEFT para el adaptador, y otros runtimes GGUF (llama.cpp, LM Studio). El autor no menciona integraciones explicitas con vLLM, TGI ni SGLang.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Para ejecucion sin GPU: los GGUF permiten inferencia en CPU con planes de usuario, aunque sin datos de velocidad publicados; el adaptador PEFT requiere Transformers en entornos de desarrollo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yosr GCC & Bilingual AR/EN PII Scrubber 2B (v1) | 2,25B + LoRA (33,6M) | No disponible | Precision exacta 0,8746; JSON valido 100% en 1.050 prompts | Apache-2.0 | Hugging Face: adaptador, GGUF, Ollama |
| Qwen/Qwen3.5-2B (base) | 2,25B | No disponible | Precision exacta 0,1971; esquema y taxonomia validos 70,48% | Apache-2.0 | Hugging Face: BF16, GGUF |
| Correcciones basadas en reglas o expresiones regulares para PII arabe | No aplica | No aplica | No disponible | No aplica | Implementacion usuario |
| Modelos NER arabes genericos de PII (p. ej. basados en sitr-arabic-pii) | No disponible | No disponible | No disponible en la informacion | Apache-2.0 (segun el dataset citado) | Hugging Face (no verificado) |

La comparacion cuantitativa se limita a un modelo base Qwen3.5-2B, porque el autor no publica cifras de otros modelos comparables. En terminos funcionales, frente a una solucion por regex el modelo incorpora formato de digitos arabigos orientales, formato hibrido y payol de dos paises (arabe e ingles), y devuelve substrings verifiables. La ventaja del LoRA es la salida estrictamente tipada (100% JSON valido) y un control de creative-free (seguimiento literal por encima del 99,8%). El precio es la dependencia de un contrato de prompt fijo y de decodificacion greedy.

## Limitaciones y advertencias
- Solo se documentan arabe e ingles; no hay datos de cobertura multilingue fuera de esos dos idiomas ni sobre dialectos arabes no escritos.
- La metrica de precision exacta es de 0,8746; el 12,5% de los spans predichos (en el sentido de error hacia la baja, no se desglosa) no coinciden exactamente con la supuesta span gold. El recall no se publica, por lo que no puede asumirse que se detectan todas las intactas.
- Dependencia del contrato: se debe usar el system prompt de system_prompt.txt y decodificacion greedy; sin ese prompt fijo la salida puede infringir el esquema.
- Riesgo de alucinacion de substrings: aunque la fidelidad como subcadena literal es alta (99,83%), no es del 100%; el sistema descendente debe validar que el fragmento devuelto existe en el documento de entrada antes de modificar.
- La evaluacion incluye slices externos con licencias distintas (CC-BY-4.0 y CC-BY-SA-4.0) que no se redistribuyen; los resultados en esos slices no pueden reproducirse sin descargar las fuentes por separado.
- La pasteurizacion del tower de vision y la emision de JSON no han sido evaluadas para uso multimodal; no debe asumirse capacidad de OCR desde imagenes.
- Uso comercial: la licencia Apache-2.0 es permisiva, pero el modelo se limita a una extraccion de datos y no constituye asesoramiento sobre cumplimiento de la PDPL ni de otras normativas aplicables; la responsabilidad de la anonimizacion y de la retencion sigue siendo del usuario.
- Riesgo de sesgo en identificacion: las etiquetas SAUDI_NATIONAL_ID, IQAMA o GCC_ID se basan en formatos numericos por pais; documentos mal formados o con prefijos combinados pueden clasificarse erroneamente, y no hay un analisis publicado sobre frontier de falsos positivos por etiqueta.
- El contencioso del documento se trata como datos no confiables, pero la evaluacion de prompt injection se basa en 25 trampas sinteticas; la robustez en otros escenarios de inyeccion no esta documentada.
- Ha recibido 0 descargas y 1 like en el momento de la recogida; la comunidad no ha validado el modelo fuera del autor, por lo que conviene usarlo solo tras una evaluacion interna.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/YosrAI/yosr-pii-gcc-qwen3.5-2b
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento YosrAI/yosr-pii-gcc-sft: https://huggingface.co/datasets/YosrAI/yosr-pii-gcc-sft
- Dataset sitr-arabic-pii: https://huggingface.co/datasets/mabahboh/sitr-arabic-pii
- Dataset gretel-pii-masking-en-v1: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- The TriCore dataset: https://huggingface.co/datasets/Bayanat-Labs/arabic-pii-eval
