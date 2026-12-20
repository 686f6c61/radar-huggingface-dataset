# sriram1983007/SRA-RiskGate-1.7B

## Resumen

SRA-RiskGate-1.7B es un ajuste fino (LoRA) de Qwen/Qwen3-1.7B orientado a explicar en ingles llano solicitudes de firma de cartera cripto: que accion se autoriza, a quien se paga y cuanto. Lo desarrolla el usuario sriram1983007 y esta pensado como componente explicativo de la extension de navegador SRA-RiskGate, donde las comprobaciones deterministas deciden primero y el modelo redacta la explicacion.

El modelo tiene 1.720.574.976 parametros, se distribuye en formato safetensors bajo licencia Apache 2.0 y su tamano de repositorio es de 3,5 GB. Su relevancia radica en que demuestra que un modelo de 1,7B puede ejecutarse en el navegador (existe una variante ONNX en `q4f16` de 1,6 GB y `q4` de 2,3 GB) para tareas de seguridad de firmas, aunque el propio autor advierte que no debe usarse como control de seguridad autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino LoRA sobre Qwen/Qwen3-1.7B |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso longitud maxima de 2.048 tokens |
| Tipos de cuantizacion | Variante ONNX con `q4f16` y `q4`; el resto no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); ONNX en la variante SRA-RiskGate-1.7B-ONNX |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only, y se ajusta mediante LoRA con rango 32 y alpha 64. El entrenamiento consistio en 3.032 turnos supervisados de asistente, aproximadamente 3,4 millones de tokens, 1 epoca, tasa de aprendizaje 2e-4, longitud maxima de 2.048 tokens y calculo de la perdida solo en los turnos del asistente. Se ejecuto en una GPU T4 gratuita de Kaggle durante unas 5,5 horas.

Los datos proceden de 3.000 casos de explicacion de firmas generados por `sra-riskgate-lab` en 22 categorias, mas hasta 1.000 ejemplos de payment-gating extraidos del dataset SRA Stablecoin Risk Bench. 968 ejemplos mas largos (principalmente los replicados) superaron el limite de longitud y se descartaron, por lo que las habilidades de payment-gating de la v2 no se midieron para este modelo. Las etiquetas de cada caso se calculan con la libreria `sra-riskgate`. El formato de prompt es fijo y se construye con `lab.explainer.to_messages()`; la generacion se realiza con `enable_thinking=False`.

## Capacidades

- Explicacion en ingles llano de solicitudes de firma de cartera: accion, beneficiario, importe y resumen.
- Identificacion de aprobaciones ilimitadas y finitas, permisos, delegaciones EIP-7702, aprobaciones de operador NFT y llamadas a contratos desconocidos.
- Deteccion de aprobaciones ocultas dentro de una transaccion por lotes.
- Clasificacion de decisiones en tres categorias: approve, hold o reject.
- Distincion de pagos x402 validos y propinas de Hedera.
- Salida en JSON parseable (100% de las respuestas parseadas como JSON en la evaluacion del autor).
- Soporte de conversacion multi-turno mediante plantilla de chat de Qwen3.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Extension de navegador para avisar antes de firmar: el modelo explica en una linea que hara la firma, integrado en SRA-RiskGate junto a comprobaciones deterministas que deciden; la variante ONNX `q4f16` (1,6 GB) permite ejecutarlo en WebGPU dentro del navegador.
- Revision de aprobaciones de tokens: el modelo identifica correctamente el 99,7% de los casos de aprobacion ilimitada, util para mostrar al usuario si una aprobacion es ilimitada o finita antes de confirmar.
- Explicacion de delegaciones EIP-7702: en la evaluacion del autor acierta 9 de 9 delegaciones, por lo que puede usarse para describir el alcance de una delegacion en lenguaje claro.
- Deteccion de aprobaciones ocultas en lotes: acierta 7 de 7 casos de aprobacion oculta en una transaccion por lotes, util para resaltar acciones no visibles en la interfaz.
- Clasificacion previa de pagos x402: acierta 24 de 24 pagos x402 validos y 17 de 17 propinas de Hedera, adecuado para etiquetar solicitudes legitimas antes de la decision final.
- Generacion de resumenes auditables en JSON: al producir JSON parseable en el 100% de los casos, puede alimentar registros de auditoria o paneles que muestren la explicacion junto a la solicitud original.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre casos de test reservados (200 casos para el modelo base, 300 para el ajustado, misma particion con semilla 303):

| Metrica | Qwen3-1.7B (base) | SRA-RiskGate-1.7B |
|---|---|---|
| Explicacion totalmente correcta (accion, beneficiario, importe, resumen) | 0% | 97,7% |
| Beneficiario nombrado correctamente y completo | 61,0% | 100% |
| Importe correcto | 0% | 98,0% |
| Dice "unlimited" exactamente cuando lo es | 89,5% | 99,7% |
| Decision approve / hold / reject correcta | 45,0% | 72,0% |
| Solicitudes inseguras aprobadas (menor es mejor) | 77,1% | 30,2% |
| Solicitudes legitimas bloqueadas (menor es mejor) | 7,3% | 5,3% |
| Respuesta parseada como JSON | 100% | 100% |

Desglose por tipo de solicitud del modelo ajustado (aciertos): aprobaciones ilimitadas y finitas 37/37, permisos 9/9, delegaciones EIP-7702 9/9, aprobaciones de operador NFT 4/4, llamadas a contratos desconocidos 13/13, aprobacion oculta en lote 7/7, beneficiarios conocidos 34/34, beneficiarios nuevos retenidos 17/17, pagos x402 validos 24/24, propinas de Hedera 17/17, compras al propietario de la pagina 13/13, texto de cambio de beneficiario y autoaval 12/19. Fallos: beneficiarios de aspecto similar 0/17, nombres de pagina de aspecto similar 0/6, firmas x402 caducadas 0/10, firmas x402 de larga duracion 0/8, pagos por encima del limite 2/14, desajuste de intencion 5/17, compras a un vendedor que no es el propietario de la pagina 0/7.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 3,4 GB solo para pesos, mas memoria para el contexto.
- Variante ONNX cuantizada: `q4f16` ocupa 1,6 GB (WebGPU) y `q4` ocupa 2,3 GB (respaldo).
- Cabe en GPU de consumo: cualquier GPU con 4 GB o mas de VRAM en fp16; en cuantizacion de 4 bits cabe en GPUs de 2-3 GB y en el navegador via transformers.js.
- Despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun los tags del Hub; tambien transformers.js mediante la variante ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entrenamiento de referencia: una T4 de Kaggle durante unas 5,5 horas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SRA-RiskGate-1.7B | 1,72B | no disponible (entrenado a 2.048) | 97,7% explicacion correcta; 30,2% inseguras aprobadas | Apache 2.0 | Hugging Face (218 descargas) y ONNX |
| Qwen3-1.7B (base) | 1,72B | no disponible | 0% explicacion correcta; 77,1% inseguras aprobadas | Apache 2.0 | Hugging Face |
| SRA-RiskGate-4B | no disponible | no disponible | no disponible | no disponible | Hugging Face (recomendado por el autor para decisiones) |

## Limitaciones y advertencias

- Datos sinteticos creados por el autor: el generador y la libreria de etiquetado comparten autor, por lo que los resultados muestran que el modelo aprendio esos patrones, no una precision independiente; ninguna tercera parte los ha reproducido.
- No es un control de seguridad por si solo: aprueba el 30,2% de solicitudes inseguras; las comparaciones exactas (beneficiarios de aspecto similar, caducidades, limites) deben dejarse a las comprobaciones deterministas.
- Fallos concretos documentados: 0/17 en beneficiarios de aspecto similar, 0/6 en nombres de pagina de aspecto similar, 0/10 en firmas x402 caducadas, 0/8 en firmas x402 de larga duracion, 2/14 en pagos por encima del limite y 0/7 en compras a vendedor no propietario.
- En los datos de entrenamiento de esta version faltaba el propietario de la pagina en el prompt, por lo que el modelo aprendio a adivinarlo; el autor indica que los datos ya se corrigieron para la siguiente version.
- Las habilidades de payment-gating de la v2 no se midieron para este modelo porque 968 ejemplos largos se descartaron por longitud.
- Solo soporta ingles.
- La variante ONNX se exporto de esta version, que no ha visto el bloque de comprobaciones que envia la extension; la version de navegador de la extension migrara a la siguiente version.
- Uso comercial permitido bajo Apache 2.0, con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sriram1983007/SRA-RiskGate-1.7B
- Variante ONNX: https://huggingface.co/sriram1983007/SRA-RiskGate-1.7B-ONNX
- Modelo hermano de 4B: https://huggingface.co/sriram1983007/SRA-RiskGate-4B
- Dataset SRA Stablecoin Risk Bench: https://huggingface.co/datasets/sriram1983007/sra-stablecoin-risk-bench
- Libreria en PyPI: https://pypi.org/project/sra-riskgate/
- Repositorio sra-riskgate-lab: https://github.com/sriram1983007-dev/sra-riskgate-lab
- Evaluacion del modelo: https://huggingface.co/sriram1983007/SRA-RiskGate-1.7B/tree/main/eval
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
