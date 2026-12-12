# Sansh8931/qwen3-1.7b-jobpost-lora

## Resumen

Sansh8931/qwen3-1.7b-jobpost-lora es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-1.7B, orientado a la extraccion estructurada de informacion a partir de anuncios de empleo indios redactados en ingles o hinglish. El adaptador transforma el texto libre de una oferta de trabajo en un objeto JSON con seis campos concretos: `role_category`, `work_mode`, `company`, `location`, `min_experience_years` y `salary_lpa_max` (este ultimo con valor nulo cuando el salario no se especifica). El autor es el usuario de Hugging Face Sansh8931 y se distribuye bajo licencia Apache 2.0.

Se trata de un modelo de nicho, no de proposito general: no busca competir en razonamiento o generacion abierta, sino resolver una tarea muy concreta de extraccion de entidades y normalizacion de campos sobre un dominio acotado (ofertas de empleo en el mercado indio, con salarios expresados en LPA, lakhs per annum). El modelo base Qwen3-1.7B aporta la capacidad linguistica y el adaptador LoRA ensena el formato de salida y el esquema de extraccion.

Su relevancia es practica para pipelines de agregacion de ofertas de empleo, ya que permite convertir texto no estructurado en registros tabulares con un modelo pequeno (1.700 millones de parametros) que puede ejecutarse en hardware modesto. El repositorio ocupa aproximadamente 0,1 GB, lo que corresponde unicamente a los pesos del adaptador, no al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3-1.7B |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-1.7B; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se entreno en fp16; cuantizaciones del base no documentadas) |
| Idiomas soportados | ingles y hinglish (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, y se implementa como LoRA mediante la libreria PEFT. No se modifican los pesos del modelo base: el adaptador anade matrices de bajo rango entrenables que ajustan el comportamiento del modelo para la tarea de extraccion. El repositorio solo contiene los pesos del adaptador (0,1 GB), por lo que para su uso es necesario cargar primero Qwen/Qwen3-1.7B y aplicar despues el adaptador.

El entrenamiento se realizo sobre 1.500 anuncios de empleo sinteticos, en precision fp16 y sobre una GPU NVIDIA T4. La model card no detalla el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO; tampoco se documentan hiperparametros del entrenamiento LoRA (rango, alpha, tasa de aprendizaje). La innovacion principal es la definicion de un esquema de salida JSON fijo y la normalizacion de salarios al formato LPA, asi como la cobertura del registro hinglish, frecuente en ofertas de empleo indias.

## Capacidades

- Extraccion de informacion estructurada: convierte una oferta de empleo en un JSON con los campos `role_category`, `work_mode`, `company`, `location`, `min_experience_years` y `salary_lpa_max`.
- Manejo de texto en ingles y hinglish, incluyendo salarios expresados en LPA.
- Normalizacion de campos: devuelve `null` en `salary_lpa_max` cuando el salario no se indica.
- Generacion de JSON con esquema fijo, adecuada para integracion en pipelines de datos.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Capacidades multilingues limitadas a los idiomas declarados (ingles y hinglish); otros idiomas no estan documentados.

## Casos de uso

- Agregacion de ofertas de empleo: procesar lotes de anuncios en ingles o hinglish y convertirlos en registros JSON normalizados para alimentar una base de datos o un panel de analitica del mercado laboral indio.
- Normalizacion de salarios: extraer y unificar el salario maximo en LPA (`salary_lpa_max`) para comparaciones entre ofertas, con manejo explicito de valores ausentes mediante `null`.
- Clasificacion de modalidad de trabajo: determinar `work_mode` (presencial, remoto, hibrido) para filtros y busquedas en portales de empleo.
- Enriquecimiento de CRM o ATS: completar fichas de candidatos u ofertas con empresa, ubicacion y experiencia minima a partir de texto libre.
- Monitorizacion de mercado: extraer `role_category` y `company` de forma masiva para estudiar tendencias de contratacion por sector y empleador.
- Preprocesamiento para modelos mayores: usar este adaptador pequeno como primer paso de extraccion barato y rapido, reservando modelos de mayor tamano para tareas de razonamiento mas complejas.
- Prototipado en hardware modesto: al apoyarse en un modelo de 1.700 millones de parametros, permite iterar en una unica GPU de consumo o en una T4, como la usada en el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo base de 1.700 millones de parametros, en fp16 se situaria en torno a 3,4 GB solo para los pesos, mas overhead de activaciones y cache KV. En cuantizacion de 8 bits o 4 bits el consumo seria menor, aunque no se documentan cuantizaciones soportadas.
- GPU recomendadas: el adaptador se entreno en una NVIDIA T4; el modelo base de 1.700 millones cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de GPUs con 6-8 GB de VRAM o mas, aunque el dato exacto no esta documentado.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar Qwen3-1.7B y aplicar el adaptador; es compatible con frameworks que soportan PEFT, como transformers con peft, y potencialmente con vLLM o TGI si admiten adaptadores LoRA. La model card solo menciona el script `predict.py` del proyecto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sansh8931/qwen3-1.7b-jobpost-lora | 1.700 M (base) + adaptador LoRA | no disponible | Extraccion de ofertas de empleo en ingles/hinglish | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B | 1.700 M | no disponible en esta ficha | Proposito general | Apache 2.0 | Hugging Face |
| Alternativas especializadas en extraccion de ofertas de empleo | no disponible | no disponible | Extraccion estructurada | no disponible | no disponible |

No se dispone de informacion sobre modelos directamente comparables en la misma tarea y dominio; la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Entrenado sobre datos sinteticos (1.500 anuncios), lo que puede limitar la generalizacion a ofertas reales con formatos, jerga o ruido no representados.
- Dominio muy acotado: solo cubre el esquema de seis campos y el contexto del mercado laboral indio con salarios en LPA.
- Idiomas limitados a ingles y hinglish; el rendimiento en otros idiomas o en variantes mixtas no esta documentado.
- Riesgo de alucinacion en campos como `company`, `location` o `salary_lpa_max` si el texto de entrada es ambiguo o incompleto; el manejo de `null` solo esta garantizado para salarios no especificados segun la model card.
- No se documentan sesgos conocidos, evaluaciones de robustez ni metricas de calidad (precision, recall, F1) sobre el esquema de extraccion.
- Al ser un adaptador LoRA, requiere el modelo base Qwen3-1.7B; el repositorio por si solo no es autosuficiente.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y validar el adaptador en datos propios antes de usarlo en produccion.
- Sin descargas ni likes registrados en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Sansh8931/qwen3-1.7b-jobpost-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
