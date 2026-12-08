# superbird-labs/l-01-document-extractor

## Resumen

L-01 Document Extractor es un adaptador LoRA publicado por superbird labs sobre el modelo base Qwen3.5-0.8B, un transformer híbrido de 24 capas y 0,8 mil millones de parámetros. Su única misión es leer un documento y devolver un objeto JSON que cumpla exactamente el JSON Schema que se le pasa en el prompt, sin añadir campos ni devolver el propio esquema como plantilla. Está entrenado con GRPO (Group Relative Policy Optimization) durante 60 pasos sobre una única GPU L40S en 27 minutos, usando el dataset público LiquidAI/structured-extraction con 5.888 documentos de entrenamiento.

El problema que resuelve es concreto y frecuente en producción: extraer datos estructurados de documentos heterogéneos (facturas, tarjetas de visita, avisos escolares, chats de soporte) sin enviar el contenido a un servicio en la nube. Al pesar menos de mil millones de parámetros, el modelo cabe en un portátil y permite que documentos privados, contratos o cartas clínicas no salgan de la máquina. Cubre 30 tipos de documento y 16 idiomas, con esquemas de 6 a 13 campos de primer nivel.

La relevancia actual está en el coste y la privacidad: un adaptador de este tamaño puede ejecutarse en CPU o en GPU de consumo, y el salto declarado sobre el modelo base es notable (del 67,6 % al 87,8 % de campos correctos en el conjunto de test retenido de 500 documentos). La receta completa, el prompt exacto y el entorno de entrenamiento son públicos, lo que permite reconstruirlo o adaptarlo a un esquema propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: 24 capas en ritmo 3:1 (18 capas gated DeltaNet + 6 capas de atención completa), ancho 1024 |
| Parametros totales | 0,8B (modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | aproximadamente 2.000 tokens (lo entrenado y evaluado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés y multilingüe (16 idiomas en la misión declarada) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA sobre PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3.5-0.8B, un modelo híbrido que alterna 18 capas de gated DeltaNet (memoria recurrente rápida) con 6 capas de atención completa (revisión profunda), en un patrón 3:1 y con ancho de 1024. El ajuste es un LoRA de rango 16 entrenado con GRPO: 60 pasos, 16 documentos por paso con 8 rollouts cada uno, respuestas de hasta 512 tokens y modo de razonamiento desactivado. Toda la computación se hizo en una sola GPU L40S en 27 minutos.

La recompensa es la fracción de campos de primer nivel que coinciden tras normalizar fechas (yyyy-mm-dd), horas (hh:mm) y cantidades como números; un JSON roto puntúa cero. El dataset de entrenamiento es LiquidAI/structured-extraction (Apache-2.0) con 5.888 documentos. El hallazgo técnico principal, según la model card, es que la mayor parte de la mejora proviene de que el modelo aprenda a devolver el objeto rellenado en lugar del esquema como plantilla, un fallo típico del modelo base. El sistema se entrenó con un prompt de sistema literal que conviene reproducir palabra por palabra, dado que los modelos pequeños son sensibles a variaciones.

## Capacidades

- Extracción de datos estructurados: convierte un documento en un objeto JSON que cumple un JSON Schema proporcionado en el prompt.
- Cobertura de 30 tipos de documento y esquemas de 6 a 13 campos de primer nivel.
- Normalización de fechas, horas y cantidades numéricas según lo pida el esquema.
- Soporte multilingüe: 16 idiomas en la misión declarada (inglés, alemán, japonés, coreano, entre otros).
- Ejecución en local y en dispositivos de gama baja, sin dependencia de la nube.
- Modo de razonamiento desactivable (`enable_thinking=False`), que es como se entrenó y evaluó.
- No se declaran capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Bandeja de entrada a CRM: extraer firmas de correo, escaneos de credenciales y correos de contacto a registros limpios de contactos, usando el esquema de CRM como JSON Schema de entrada.
- Recibos y facturas a filas de base de datos: normalizar fechas, totales y monedas al formato que exija el esquema, con la ventaja de que el modelo ya ha aprendido a respetar formatos de fecha y hora.
- Documentos privados sin conexión: contratos, cartas clínicas o expedientes que no pueden salir de la máquina se procesan en un portátil, lo que elimina el riesgo de fuga de datos a un proveedor externo.
- Digitalización de avisos escolares o administrativos: extraer hora de inicio, fecha y destinatario de notificaciones en varios idiomas, como el ejemplo coreano de la model card.
- Clasificación y enrutado de tickets de soporte: convertir chats o correos en un JSON con categoría, fecha de incidencia y datos del cliente, útil para triaje automático.
- Procesamiento por lotes en el borde: ejecutar la extracción en un portátil o en un servidor pequeño durante la ingesta, sin coste por token y con latencia predecible.
- Reentrenamiento para un dominio propio: al ser la receta y el entorno públicos, un equipo puede apuntar el mismo pipeline GRPO a su propio esquema y dataset.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Modelo / checkpoint | Campos correctos (500 documentos retenidos) |
|---|---|
| Qwen3.5-0.8B base | 67,6 % |
| Paso 20 | 84,5 % |
| Paso 40 | 86,4 % |
| Paso 60 (L-01) | 87,8 % |

Comprobación externa con `transformers` + `peft` sobre los primeros 48 documentos de test: 77,6 % → 91,6 %, con 2 de los 48 documentos empeorados. Decodificación greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecución.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 0,8B de parámetros en bfloat16 el modelo base ocupa del orden de 1,6 GB, más el adaptador LoRA (rango 16), por lo que cabe holgadamente en GPU de consumo.
- GPU recomendadas: el autor entrenó en una L40S; para inferencia basta una RTX 3060/4060 o superior, y es viable en CPU para volúmenes moderados.
- Cabe en GPU de consumo: sí, por el tamaño del modelo base.
- Opciones de despliegue: `transformers` + `peft` (receta oficial de la model card); el formato es safetensors, por lo que también es convertible a otros runners, aunque no se documentan recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L-01 Document Extractor | 0,8B | ~2.000 tokens | Extracción JSON con esquema, ajuste GRPO | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | Generación general | Apache-2.0 (según base) | Hugging Face |
| cetusian/spinnex-0.8b | 0,8B | ~2.000 tokens | Misma unidad publicada con otro nombre | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento se limita al salto base → ajustado (67,6 % → 87,8 %).

## Limitaciones y advertencias

- La evaluación se hizo sobre campos de primer nivel; dentro de listas (asistentes, líneas de factura) un solo error penaliza el campo completo.
- Documentos de más de ~2.000 tokens quedan fuera del alcance entrenado; 14 documentos de test no caben y cuentan como fallo antes y después del ajuste.
- Resultados de una sola ejecución y una sola semilla; no hay validación cruzada publicada.
- El modelo base tiende a devolver el esquema como plantilla en lugar del objeto rellenado; conviene usar el prompt de sistema exacto con el que se entrenó.
- Riesgo de alucinación en campos no presentes en el documento, especialmente fechas y horas, como muestra el ejemplo del chat japonés.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-0.8B.
- Solo se declaran 16 idiomas; el rendimiento fuera de ellos no está evaluado.
- Repositorio de 0,0 GB y 45 descargas en el momento de la consulta: ecosistema muy reciente y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbird-labs/l-01-document-extractor
- Demos (model hangar): https://huggingface.co/spaces/cetusian/model-hangar
- Documentación y receta: https://docs.superbirdlabs.com/models/l-01/
- Ejecución offline: https://docs.superbirdlabs.com/models/l-01/#run-it
- Catálogo de modelos: https://superbirdlabs.com/units
- Modelos personalizados: https://superbirdlabs.com/business
- Dataset: https://huggingface.co/datasets/LiquidAI/structured-extraction
- Entorno de entrenamiento: https://github.com/invergent-ai/surogate/blob/main/environments/doc-extract/doc_extract.py
- Motor surogate: https://github.com/invergent-ai/surogate
- Kit de extracción: https://docs.surogate.ai/engine/examples/kits/extract/
- Publicación alternativa: https://huggingface.co/cetusian/spinnex-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
