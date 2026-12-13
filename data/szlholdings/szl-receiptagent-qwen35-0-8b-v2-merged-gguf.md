# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged-GGUF

## Resumen

El modelo szl-receiptagent-qwen35-0.8b-v2-merged-GGUF es una cuantizacion en formato GGUF (Q4_K_M) del modelo base SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged, publicada por el mismo autor (SZLHOLDINGS) el 2 de diciembre de 2026. Por el nombre se infiere una base de la familia Qwen (etiquetada como "qwen35") de aproximadamente 0,8 mil millones de parametros, aunque el dato real de safetensors del modelo base asciende a 752.393.024 parametros. El modelo esta orientado a generacion de texto conversacional y, segun su denominacion, a tareas de agente sobre recibos ("receipt agent").

La model card es deliberadamente escueta y no aporta informacion sobre arquitectura, datos de entrenamiento, idiomas ni capacidades. Se limita a declarar la procedencia de la cuantizacion ("estate acceleration campaign 1 on Massed A6000") y enlaza a un conjunto de registros de procedencia (ledger de recibos y auditorias de cobertura de fichas) del denominado "SZL estate". Esta ausencia de documentacion tecnica es relevante para cualquier evaluacion: la mayor parte de los datos de esta ficha no pueden confirmarse con la informacion disponible.

El interes practico del modelo radica en su tamano reducido (menos de 800 millones de parametros) y su empaquetado GGUF, que permite ejecucion en CPU o en GPUs de consumo con requisitos de memoria muy bajos. Sin embargo, la falta de benchmarks, de descripcion de arquitectura y de idiomas soportados obliga a tratar cualquier afirmacion de capacidad como no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por el nombre, base de la familia Qwen; no confirmado en la model card) |
| Parametros totales | 752.393.024 (dato de safetensors del modelo base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizacion); el modelo base se distribuye presumiblemente en safetensors, no confirmado |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base. La model card no describe si se trata de un transformer decoder-only clasico, un modelo hibrido o alguna variante con atencion lineal. Por la nomenclatura ("qwen35") y el tamano (752 millones de parametros) se puede conjeturar una base de la familia Qwen, pero esta afirmacion no esta respaldada por la documentacion proporcionada y debe tratarse como no confirmada.

Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO o tecnicas de ajuste fino. La unica informacion tecnica verificable es el proceso de cuantizacion: una conversion a GGUF Q4_K_M realizada en una infraestructura con GPUs A6000, segun la propia model card. El autor declara explicitamente "facts only; no capability claims", lo que refuerza la ausencia de afirmaciones sobre rendimiento o capacidades.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation y la etiqueta "conversational" aparece en los tags del repositorio.
- Orientacion a tareas de agente sobre recibos: el nombre del modelo sugiere un ajuste para extraccion o procesamiento de informacion de recibos, aunque no se documenta el formato de entrada/salida ni el esquema de datos.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que el modelo puede servirse a traves de la infraestructura de endpoints de Hugging Face.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (la denominacion "agent" no viene acompanada de especificaciones).
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Procesamiento de recibos en local: con menos de 800 millones de parametros y cuantizacion Q4_K_M, el modelo puede ejecutarse en un portatil o en una CPU de servidor modesto para extraer campos estructurados de recibos (fecha, importe, comercio) en entornos con requisitos de privacidad, sin enviar documentos a la nube. La idoneidad concreta no esta verificada por benchmarks.
- Clasificacion y enrutado de documentos en pipelines de back office: dado su tamano, puede integrarse como primer eslabon de un pipeline que clasifique documentos antes de pasarlos a un modelo mayor, reduciendo coste por documento.
- Prototipado rapido de asistentes conversacionales: el formato GGUF y la licencia Apache 2.0 permiten desplegar un chatbot de dominio acotado en llama.cpp u Ollama en minutos, util para validar flujos antes de invertir en modelos mayores.
- Extraccion de datos en dispositivos edge: al caber en memoria de GPUs de consumo y en CPU, es candidato para aplicaciones de movilidad o IoT donde no hay conectividad fiable.
- Generacion de resumenes de gastos: el modelo podria resumir lotes de recibos en informes de gasto, aunque la calidad en contextos largos no esta documentada.
- Filtrado y preprocesado en pipelines de CI/CD de datos: uso como modelo ligero para normalizar texto extraido por OCR antes de su validacion por reglas o por un modelo superior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 752 millones de parametros en Q4_K_M, el peso del modelo ronda los 0,5 GB (tamano del repo), por lo que la inferencia completa cabe en menos de 1 GB de memoria adicional al contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre es suficiente en la practica; una RTX 3060, RTX 4060 o superior ofrece margen holgado. Para lotes grandes o contextos largos, una A6000 o A100 estarian sobredimensionadas pero son validas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (GTX 1650 en adelante) e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag endpoints_compatible sugiere soporte en los endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles. Por el tamano, se espera una latencia baja en GPU y moderada en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| szl-receiptagent-qwen35-0.8b-v2-merged-GGUF | 752 M | no disponible | Apache 2.0 | GGUF Q4_K_M | Documentacion minima, sin benchmarks |
| Qwen2.5-0.5B-Instruct | 494 M | 32 768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo de referencia de la familia Qwen, ampliamente documentado |
| Qwen2.5-1.5B-Instruct | 1 540 M | 32 768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Alternativa de mayor tamano con documentacion completa |
| SmolLM2-1.7B-Instruct | 1 700 M | 8 192 tokens (segun documentacion publica) | Apache 2.0 | safetensors, GGUF | Modelo pequeno de Hugging Face con benchmarks publicados |

La comparacion se basa en datos publicos de los modelos alternativos; para el modelo de esta ficha no hay datos de rendimiento que permitan una comparacion cuantitativa. La principal diferencia frente a las alternativas es la ausencia de documentacion tecnica y de evaluaciones publicadas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al no describirse los datos de entrenamiento, no es posible evaluar sesgos de genero, idioma o dominio.
- Riesgo de alucinacion: no evaluado. En tareas de extraccion de recibos, la ausencia de benchmarks impide garantizar precision en campos criticos como importes o fechas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan declarados; no debe asumirse soporte del castellano ni de contextos largos.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial y modificacion, pero el autor no ofrece garantias sobre el origen de los datos de entrenamiento del modelo base.
- Caveats para produccion: la model card declara explicitamente que no se hacen afirmaciones de capacidad ("no capability claims"); el modelo no debe desplegarse en produccion sin una evaluacion propia sobre el dominio objetivo. Ademas, la fecha de creacion (diciembre de 2026) y la naturaleza de los enlaces de procedencia (ledger interno del "SZL estate") no aportan validacion externa independiente.
- El repositorio tiene 645 descargas y 0 likes en el momento de la consulta, lo que sugiere una adopcion muy limitada y escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged-GGUF
- Modelo base (referenciado en la model card): https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged
- Ledger de recibos (wave-logs): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Registros de procedencia del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
