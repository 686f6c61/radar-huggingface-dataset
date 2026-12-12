# prakhya15/olmo-7b-cfg-guacamol-500k

## Resumen

OLMo-7B-CFG-GuacaMol-500k es un adaptador LoRA entrenado sobre el checkpoint OLMo-7B afinado previamente con PubChem (harindhar10/OLMo-7B-fsdp-Pubchem-2.5M-1epochs-eos). Lo desarrolla el usuario prakhya15 y su proposito es la generacion de moleculas en formato SMILES condicionada por propiedades fisicoquimicas concretas (LogP, TPSA, QED y SAS) mediante classifier-free guidance (CFG). No es un modelo autonomo: requiere descargar y cargar el modelo base junto con el adaptador.

La relevancia del proyecto reside en su enfoque metodologico: en lugar de un fine-tuning convencional, aplica CFG en el proceso de decodificacion para dirigir la generacion hacia objetivos de propiedad normalizados con estadisticas fijas del dataset GuacaMol 500k. El autor publica una evaluacion preliminar con metricas de validez, unicidad, novedad y desviacion absoluta media por propiedad, lo que permite valorar el comportamiento del sistema sin reproducir el benchmark completo de ChemFM.

El adaptador tiene un tamano de repositorio de 1,7 GB y se distribuye bajo licencia Apache-2.0, heredada del modelo base. Es un recurso de investigacion para generacion molecular condicional, no un modelo listo para produccion farmaceutica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OLMo-7B) con adaptador LoRA |
| Parametros totales | 7B en el modelo base; el adaptador LoRA es de rango 8 (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base OLMo-7B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dominio de uso es SMILES, no lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA + tokenizer + configuraciones JSON) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre OLMo-7B, un transformer decoder-only, cuyo checkpoint base fue afinado con 2,5 millones de moleculas de PubChem durante una epoca. Sobre esa base, prakhya15 entrena un LoRA con rango 8, alpha 16 y dropout 0,05 durante 2 epocas sobre un dataset derivado de GuacaMol de 500 000 moleculas. El entrenamiento condiciona la generacion en cuatro propiedades: LogP, TPSA, QED y SAS.

La innovacion tecnica principal es el uso de classifier-free guidance en la decodificacion: se combinan las distribuciones condicionada e incondicional con una escala CFG ajustable por propiedad (desde 1,5 hasta 3,0 en los experimentos reportados). El repositorio incluye el fichero `guacamol_500k.json` con las estadisticas de normalizacion de propiedades, que deben usarse obligatoriamente en inferencia; el autor advierte explicitamente de no sustituirlas por otras. El codigo de decodificacion CFG esta disponible en un repositorio de GitHub enlazado en la model card.

## Capacidades

- Generacion de moleculas en formato SMILES condicionada por valores objetivo de LogP, TPSA, QED y SAS.
- Generacion condicionada por una o varias propiedades simultaneamente (hasta tres en la evaluacion publicada).
- Control de la intensidad del condicionamiento mediante la escala CFG.
- Generacion incondicional como caso base del esquema CFG.
- Produccion de moleculas validas, unicas y novedosas segun las metricas preliminares del autor.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documentan capacidades multilingues en lenguaje natural.

## Casos de uso

- Exploracion de espacio quimico condicionado: generar bibliotecas de moleculas con valores objetivo de LogP o TPSA para estudiar regiones concretas del espacio quimico antes de sintetizar candidatos.
- Filtrado temprano en descubrimiento de farmacos: producir moleculas con QED alto y SAS bajo para priorizar candidatos con buena drug-likeness y sintetizabilidad razonable.
- Generacion multiobjetivo: usar el condicionamiento simultaneo en TPSA, LogP y SAS para obtener moleculas que cumplan varios criterios fisicoquimicos a la vez, con la escala CFG como palanca de compromiso.
- Aumento de datos para modelos predictivos: generar moleculas novedosas con propiedades controladas para ampliar datasets de entrenamiento de modelos QSAR.
- Investigacion metodologica en generacion condicional: comparar el esquema CFG frente a otras tecnicas de condicionamiento (prompting, RL, filtrado) usando las metricas de validez, unicidad, novedad y MAD.
- Estudio de la relacion entre escala CFG y diversidad: analizar como afecta la escala de guiado a la validez y a la desviacion respecto al objetivo, usando los puntos de operacion reportados (1,5 a 3,0).

## Benchmarks y rendimiento

Evaluacion preliminar del autor sobre 1002 moleculas solicitadas por propiedad (334 muestras por objetivo):

| Propiedad | Escala CFG | Validez | Unicidad (sobre validas) | Novedad (sobre unicas validas) | Desviacion absoluta media |
|---|---:|---:|---:|---:|---:|
| LogP | 1,5 | 96,51 % | 100,00 % | 99,38 % | 0,5506 |
| TPSA | 2,0 | 95,61 % | 100,00 % | 99,48 % | 7,4563 |
| QED | 2,5 | 96,10 % | 99,89 % | 99,46 % | 0,0864 |
| SAS | 2,5 | 95,70 % | 99,89 % | 98,64 % | 0,2112 |
| SAS + TPSA | 3,0 | 88,28 % | 99,319 % | 99,32 % | 0,2026 / 6,6204 |
| SAS + LogP | 3,0 | 87,28 % | 99,770 % | 98,96 % | 0,2142 / 0,4620 |
| TPSA + LogP | 2,0 | 93,29 % | 100,00 % | 99,35 % | 6,6671 / 0,47066 |
| TPSA + LogP + SAS | 3,0 | 91,87 % | 98,320 % | 99,25 % | 6,324 / 0,4897 / 0,2165 |

El autor indica que estos resultados son preliminares y no constituyen una reproduccion exacta del benchmark de ChemFM. No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 1,7 GB, pero la inferencia requiere cargar el modelo base OLMo-7B completo (unos 14 GB en fp16, aproximadamente 28 GB en fp32).
- No se dispone de estimaciones de VRAM para cuantizaciones concretas en la informacion proporcionada.
- GPU recomendadas: no disponible de forma explicita; por tamano del modelo base, se requiere al menos una GPU con 16-24 GB de VRAM en fp16 (A100, H100, L40S, RTX 4090) o configuraciones multi-GPU.
- En consumer GPU: previsiblemente viable en RTX 4090 (24 GB) con el modelo base en fp16; el adaptador en si es ligero.
- Opciones de despliegue: no se documentan frameworks concretos (vLLM, TGI, llama.cpp, Ollama) en la model card; el autor proporciona codigo de decodificacion CFG propio en GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia cualitativa:

| Modelo | Parametros | Contexto | Condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OLMo-7B-CFG-GuacaMol-500k (este) | 7B + LoRA r8 | no disponible | CFG sobre LogP/TPSA/QED/SAS | Apache-2.0 | Hugging Face |
| Modelo base PubChem (harindhar10/OLMo-7B-fsdp-Pubchem-2.5M-1epochs-eos) | 7B | no disponible | Sin condicionamiento por propiedades documentado | Apache-2.0 (segun model card del base) | Hugging Face |
| Alternativas de generacion molecular condicional | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: sin el checkpoint base no funciona.
- Los resultados son preliminares y el propio autor descarta que reproduzcan exactamente el benchmark de ChemFM.
- Las moleculas generadas requieren validacion quimica, sintetica y experimental independiente; la coincidencia con propiedades objetivo no demuestra actividad biologica, seguridad ni eficacia.
- La normalizacion debe usar exclusivamente `guacamol_500k.json`; sustituir las estadisticas invalida el condicionamiento.
- La validez cae hasta el 87-88 % en configuraciones multiobjetivo con escala CFG 3,0, lo que implica descartar una fraccion relevante de muestras.
- Riesgo de sesgo hacia el espacio quimico de PubChem y GuacaMol, con posible infrarepresentacion de quimiotipos poco frecuentes.
- No hay informacion sobre sesgos, idiomas ni comportamiento fuera del dominio SMILES.
- La licencia Apache-2.0 del adaptador depende de los terminos del modelo base; conviene revisar la model card del checkpoint original antes de uso comercial.
- No se documentan cuantizaciones ni soporte en frameworks de inferencia estandar, lo que limita su despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prakhya15/olmo-7b-cfg-guacamol-500k
- Modelo base: https://huggingface.co/harindhar10/OLMo-7B-fsdp-Pubchem-2.5M-1epochs-eos
- Codigo de decodificacion CFG: https://github.com/gotnochill815-web/cfg_molecular_generation
