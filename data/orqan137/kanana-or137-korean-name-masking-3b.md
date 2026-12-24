# orqan137/Kanana-OR137-Korean-Name-Masking-3B

## Resumen
Kanana-OR137-Korean-Name-Masking-3B es un modelo de etiquetado de tokens (token classification) especializado en detectar y enmascarar nombres propios de personas en texto coreano, devolviendo los offsets de caracteres correspondientes. Lo publica el usuario orqan137 como parte de la serie OR137 Guard y consiste en un LoRA de rango 16 mas una cabeza BIO de 13 etiquetas entrenados sobre el backbone kakaocorp/kanana-2-3b-instruct, con una adaptacion de atencion bidireccional explicita para que cada caracter aproveche el contexto izquierdo y derecho.

El caso de uso central es la proteccion de datos personales (PII) en flujos de procesamiento de texto coreano: anonimizar nombres en solicitudes de clientes antes de indexarlas o compartirlas. Ademas del enmascarado de nombres, aplica reglas separadas para correos electronicos, telefonos coreanos y cadenas con apariencia de numero de registro residente con fechas validas. Es relevante ahora porque ofrece una aproximacion local y auditable frente a servicios de redaccion externos, aunque con un modelo de 3B que es mas pesado que las alternativas basadas en encoders compactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (backbone Kanana 2 3B instruct) con atencion bidireccional explicita, adaptado con LoRA r=16 y cabeza BIO de 13 etiquetas |
| Parametros totales | 3.207.670.797 (incluyendo adaptador y cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los ejemplos usan safetensors en precision completa con inferencia en CPU) |
| Idiomas soportados | Coreano (ko) |
| Licencia | kanana-open-license (licencia "other" definida por Kakao; aplicar tambien la del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte del instruct backbone kakaocorp/kanana-2-3b-instruct y lo adapta con un LoRA nuevo de rango 16 y una cabeza de clasificacion BIO con 13 etiquetas. La innovacion principal es el uso de atencion bidireccional explicita, de modo que el codificador resultante puede usar tanto contexto a izquierda como a derecha por caracter; la model card indica que esta adaptacion es local y que el modelo no es el "Kanana Decide" nativo ni un sistema de decisiones aprendido de politicas de privacidad. Se requiere invocar el wrapper `kanana_privacy` proporcionado, ya que un pipeline generico de token-classification no reproduce la codificacion por caracter ni la adaptacion de atencion.

El entrenamiento principal usolo 19.001 oraciones durante 2 epocas, con 1.188 pasos de optimizador y 27.034.125 parametros actualizados. La seleccion de epoca se hizo solo con 2.000 oraciones de desarrollo (epoca 2). La evaluacion se realizo sobre 4.999 oraciones de KLUE NER previamente observadas con coincidencia estricta de caracteres originales. Existe un adaptador adicional opcional llamado `office`, entrenado con 1.800 oraciones de KLUE NER y 3.000 del dataset townboy/korean-pii-dataset, con LoRA 22-31, BIO, r=16, learning rate 3e-5, threshold 0,64 y semilla 613.

## Capacidades
- Deteccion y enmascarado de nombres de personas en texto coreano con devolucion de offsets de caracter.
- Reglas independientes para correos electronicos, telefonos coreanos y cadenas con apariencia de numero de registro residente con fechas validas.
- Clasificacion de tokens en esquema BIO con 13 etiquetas.
- Adaptador opcional `office` orientado a documentos sinteticos con plantilla de estilo documental.
- Inferencia completamente local sobre safetensors, sin codigo remoto personalizado ni peticiones de red con el texto del documento.
- No soporta tool calling, agentes, vision, audio ni modo thinking segun la informacion disponible.

## Casos de uso
- Anonimizacion previa a la indexacion de solicitudes de clientes: el modelo enmascara nombres antes de construir indices de busqueda, gestionando el texto coreano con offsets de caracter que permiten reemplazos precisos en el texto original.
- Cumplimiento de privacidad en pipelines de correo o soporte: las reglas separadas para correos y telefonos permiten redactar comunicaciones internas antes de archivarlas o enviarlas a terceros, complementando la deteccion de nombres.
- Procesamiento de documentos sinteticos de oficina: el adaptador `office` mejora el F1 de spans PERSON en K-PII-Bench de 85,97 a 90,67 puntos porcentuales, y reduce falsosalarmas de 274 a 137 en el mismo conjunto de 1.024 muestras, por lo que es adecuado para anonimizar documentos generados por plantilla.
- Construccion de datasets de entrenamiento anonimizados: sirve para preprocesar corpus coreanos y eliminar identificadores antes de compartirlos o publicarlos, manteniendo consistencia al devolver offsets.
- Revision humana asistida de PII: los offsets permiten que un revisor senale rapidamente las coincidencias y verifique manualmente nombres perdidos antes de compartir el resultado, tal como recomienda la propia model card.
- Filtro previo en herramientas de analisis: puede colocarse al inicio de un pipeline de ingest para enmascarar nombres en textos que luego se envian a otros modelos o buscadores, dado que la inferencia es local y no envia texto por red.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision de nombres (por defecto) | 93,55 % |
| Recall de nombres (por defecto) | 93,25 % |
| F1 de persona (por defecto) | 93,40 % |
| Falsos positivos en oraciones sin nombres | 1,33 % |
| F1 de persona en `office` (K-PII-Bench, n=1.024) | 90,67 % frente a 85,97 % por defecto |
| Falsos positivos en `office` (K-PII-Bench) | 137 frente a 274 por defecto |
| Nombres perdidos en `office` (K-PII-Bench) | 142 frente a 162 por defecto |
| Documentos con todos los spans correctos (`office`) | 850 de 1.024 frente a 749 por defecto |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita, aunque con 3.207 M de parametros en precision completa se sitúa en torno a 12-13 GB; la model card indica que es mas pesado que lineas base de encoders compactos.
- La model card solo documenta inferencia en CPU (lock para Linux x86-64 y Python 3.12); no confirma aceleracion por GPU.
- No se especifican GPU recomendadas (A100, H100, RTX 4090) ni si cabe en GPU de consumo.
- Opciones de despliegue: wrapper `kanana_privacy.py` en local con `transformers`, cargando safetensors locales; no se documenta vLLM, llama.cpp, Ollama ni TGI, y un pipeline generico de token-classification no reproduce el comportamiento.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos comparativos publicados con modelos similares en la informacion proporcionada. Como referencia estructural, la model card lo contrasta cualitativamente con "compact encoder baselines", sin nombrarlos ni medir diferencias.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kanana-OR137-Korean-Name-Masking-3B | 3.207 M | No disponible | kanana-open-license | Hugging Face |
| Encoder compacto para NER coreano | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Con el umbral `--person-threshold 0.87` puede reducir falsos positivos, pero se pierden mas nombres; la propia model card recomienda revisar manualmente el texto tras enmascarar antes de compartirlo.
- La evaluacion principal se realizo sobre un entorno concreto con 4.999 oraciones de KLUE NER ya observadas, no sobre un test limpio completamente nuevo.
- El adaptador `office` reduce ligeramente el F1 de nombres general (de 93,27 a 93,13 en 4.999 oraciones), por lo que no se recomienda como predeterminado.
- Los documentos sinteticos comparten plantillas con evaluaciones previas, lo que puede inflar las mejoras del adaptador `office`; la model card menciona un intervalo bootstrap del 95 % de +2,66 a +7,00 puntos.
- La licencia kanana-open-license debe respetarse y ademas hay que retener la licencia y los avisos del modelo base kakaocorp/kanana-2-3b-instruct; no se distinguen terminos comerciales especificos en la informacion disponible.
- No es un sistema de decisiones de politica de privacidad: solo aplica deteccion de nombres y reglas estructurales; minimos errores pueden filtrar datos.
- Solo cubre coreano y carece de capacidades conversacionales, tool calling, razonamiento avanzado o multimodalidad.
- El modelo es mas pesado que encoders compactos, lo que encarece su despliegue en produccion.
- Se requiere usar el wrapper proporcionado y fijar una revision inmutable del modelo y del base para reproducibilidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-OR137-Korean-Name-Masking-3B
- README en coreano: https://huggingface.co/orqan137/Kanana-OR137-Korean-Name-Masking-3B/blob/main/README_KO.md
- Reproduccion: https://huggingface.co/orqan137/Kanana-OR137-Korean-Name-Masking-3B/blob/main/REPRODUCTION.md
- Seguridad: https://huggingface.co/orqan137/Kanana-OR137-Korean-Name-Masking-3B/blob/main/SECURITY.md
- Benchmarks: https://huggingface.co/orqan137/Kanana-OR137-Korean-Name-Masking-3B/blob/main/benchmarks.json
- Vista de ejemplos: https://huggingface.co/orqan137/Kanana-OR137-Korean-Name-Masking-3B/blob/main/examples/viewer.html
- Modelo serie G01 AgentGuard: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B
- Modelo serie G02 URLGate: https://huggingface.co/orqan137/URLGate-Init-0.1-0.5M
- Herramientas de agente: https://huggingface.co/orqan137/Kanana-OR137-Agent-Decisions
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Dataset KLUE: https://huggingface.co/datasets/klue/klue
- Dataset townboy/korean-pii-dataset: https://huggingface.co/datasets/townboy/korean-pii-dataset
- Dataset K-PII-Bench: https://huggingface.co/datasets/woohyun212/k-pii-bench
