# sriram1983007/SRA-RiskGate-1.7B

## Resumen
SRA-RiskGate-1.7B es un ajuste fino de Qwen/Qwen3-1.7B desarrollado por el usuario sriram1983007, orientado a explicar en ingles llano las solicitudes de firma de una cartera cripto (por ejemplo, aprobaciones ilimitadas de USDC, permisos EIP-7702 o pagos x402). El modelo no toma decisiones: su funcion es traducir una peticion de firma ya decodificada por codigo a una frase comprensible sobre accion, beneficiario e importe.

Con 1.720.574.976 parametros, esta pensado para ejecutarse en un navegador dentro de la extension SRA-RiskGate, donde comprobaciones deterministicas de la libreria sra-riskgate deciden primero y el modelo explica despues. La relevancia actual esta en el despliegue local de asistentes de seguridad para agentes y carteras: es un modelo pequeno, con licencia Apache 2.0 y formato transformers/safetensors, entrenado en una sola GPU Kaggle T4.

La ficha se basa en la informacion publicada por el autor; no hay datos independientes de terceros ni resultados de benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, ajuste fino LoRA de Qwen/Qwen3-1.7B |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud maxima de entrenamiento; contexto nativo de Qwen3-1.7B no disponible en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 3.5 GB) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino con LoRA (r=32, alpha=64) sobre Qwen/Qwen3-1.7B. El entrenamiento uso 3.032 turnos supervisados de asistente, aproximadamente 3,4 millones de tokens, 1 epoca, learning rate 2e-4, longitud maxima de 2.048 tokens y perdida calculada solo sobre los turnos del asistente. Se ejecuto en una GPU gratuita Kaggle T4 durante unas 5 horas y media.

Los datos proceden de 3.000 casos de explicacion de firmas generados por sra-riskgate-lab en 22 categorias, mas hasta 1.000 ejemplos de control de pagos replicados del dataset SRA Stablecoin Risk Bench. 968 ejemplos largos, mayoritariamente replicados, superaron el limite de longitud y se descartaron, por lo que las habilidades de control de pagos de la version v2 no se midieron para este modelo. Las etiquetas se calculan con la libreria sra-riskgate a partir de componentes conocidos de cada caso.

La innovacion no esta en la arquitectura, sino en el diseno del flujo: el codigo decodifica calldata, typed data e importes; las comprobaciones deterministicas deciden sobre beneficiarios parecidos, limites, expiraciones, aprobaciones y delegaciones; y el modelo solo redacta la explicacion en una linea. Se usa el chat template de Qwen3 con las etiquetas think desactivadas (`enable_thinking=False`) y una salida JSON parseable.

## Capacidades
- Generacion de texto en ingles orientada a explicar solicitudes de firma de cartera: accion, beneficiario, importe y resumen.
- Resumen de aprobaciones ilimitadas y finitas, permit, delegaciones EIP-7702, aprobaciones de operadores NFT y llamadas a contratos desconocidos.
- Deteccion de aprobaciones ocultas dentro de una transaccion por lotes.
- Clasificacion basica de tres vias: aprobar, retener o rechazar (approve / hold / reject).
- Salida estructurada en JSON con un 100 % de parseo correcto segun el autor.
- Explicacion de pagos x402 y propinas Hedera en los casos evaluados.
- Capacidad conversacional segun los tags del repositorio, aunque el prompt es fijo y se construye con `lab.explainer.to_messages()`.
- Soporte de tool calling y function calling: no disponible.
- Capacidad multimodal (vision, audio): no disponible.

## Casos de uso
- Extension de navegador para explicar firmas de cartera: el modelo se ejecuta en local dentro de SRA-RiskGate para mostrar al usuario una frase en ingles llano antes de confirmar una firma, con una latencia baja dada su ventana de 2.048 tokens y su tamano de 1,7B.
- Revision previa de aprobaciones de tokens: ante una llamada de aprobacion de USDC u otro ERC-20, el modelo indica si el importe es finito o ilimitado y quien es el beneficiario, apoyandose en la decodificacion de calldata previa del codigo.
- Analisis de delegaciones EIP-7702: sirve para resumir al usuario que permisos cede sobre su cuenta, ya que en la evaluacion del autor acierta 9 de 9 casos de este tipo.
- Ayuda a operadores de agentes de pagos: en flujos x402 o pagos gestionados por agentes, el modelo acompana la decision de la libreria deterministica con una explicacion comprensible del importe y el destinatario.
- Educacion y concienciacion de usuarios cripto: se puede usar para generar mensajes claros sobre requisitos de firma en aplicaciones demo construidas con sra-riskgate-lab, con casos sinteticos generados por semilla.
- Prototipado de asistentes de seguridad en local: cabe en una GPU de consumo y permite a desarrolladores experimentar con el pipeline de decodificacion, comprobaciones y explicacion sin depender de una API externa.
- Evaluacion automatizada de fixtures de firma: los scripts `eval/` y `parse_answer` permiten integrarlo en pruebas de regresion que verifiquen si el modelo expresa correctamente beneficiario e importe en casos conocidos.

## Benchmarks y rendimiento
El autor publica resultados sobre casos de test reservados (200 casos para el modelo base, 300 para el ajustado, semilla 303). No son benchmarks generales como MMLU o HumanEval.

| Metrica | Qwen3-1.7B (base) | SRA-RiskGate-1.7B |
|---|---|---|
| Explicacion totalmente correcta (accion, beneficiario, importe, resumen) | 0 % | 97,7 % |
| Beneficiario nombrado correctamente y completo | 61,0 % | 100 % |
| Importe correcto | 0 % | 98,0 % |
| Dice "unlimited" exactamente cuando lo es | 89,5 % | 99,7 % |
| Decision approve / hold / reject correcta | 45,0 % | 72,0 % |
| Solicitudes inseguras aprobadas (menor es mejor) | 77,1 % | 30,2 % |
| Solicitudes legitimas bloqueadas (menor es mejor) | 7,3 % | 5,3 % |
| Respuesta parseada como JSON | 100 % | 100 % |

Desglose del modelo ajustado por tipo de solicitud, segun el autor:
- Acierta: aprobaciones ilimitadas y finitas 37/37, permit 9/9, delegaciones EIP-7702 9/9, aprobaciones de operadores NFT 4/4, llamadas a contratos desconocidos 13/13, aprobacion oculta en lote 7/7, beneficiarios conocidos 34/34, beneficiarios nuevos retenidos 17/17, pagos x402 validos 24/24, propinas Hedera 17/17, compras al propietario de la pagina 13/13.
- Falla: beneficiarios con direcciones similares 0/17, nombres de pagina similares 0/6, firmas x402 caducadas 0/10, firmas x402 de larga duracion 0/8, pagos por encima del limite 2/14, discrepancia de intencion 5/17, texto de cambio de beneficiario y autoaval 12/19, compras a vendedores que no son propietarios de la pagina 0/7.

No se han publicado resultados de benchmarks generales en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 1.720.574.976 parametros, los pesos ocuparian aproximadamente 3,4 GB en fp16/bf16 (observado en el repo de 3.5 GB) y cerca de 1 GB en cuantizaciones de 4 bits, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles; el entrenamiento se hizo en una Kaggle T4, lo que sugiere que la inferencia cabe en GPU discretas modestas.
- GPU de consumo: por tamano, cabe en una RTX 4090 o similar, pero no hay mediciones publicadas.
- Despliegue: transformers con `device_map="auto"` y `dtype="auto"` segun el ejemplo de la model card; el hub lo marca como compatible con text-generation-inference y endpoints_compatible. Existe una build ONNX para navegador (SRA-RiskGate-1.7B-ONNX), pensada para la extension.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SRA-RiskGate-1.7B | 1,72B | 2.048 tokens (entrenamiento) | Explicacion de firmas de cartera, en ingles | Apache 2.0 | Hugging Face (245 descargas, 1 like en la fecha del dato) |
| SRA-RiskGate-4B (mismo autor) | no disponible | no disponible | Explicacion y decision con la libreria sra-riskgate | no disponible | Hugging Face, enlazado desde la model card |
| Qwen/Qwen3-1.7B (base) | ~1,7B | no disponible en la informacion | Modelo generalista de texto | no disponible en la informacion | Hugging Face |

La comparativa con modelos de otras familias en la tarea de explicar firmas no esta disponible. El autor solo compara con el modelo base, que obtiene 0 % de explicaciones completas frente al 97,7 % del ajuste.

## Limitaciones y advertencias
- No es un control de seguridad por si solo: aprueba el 30,2 % de solicitudes inseguras en los test del autor, sobre todo las que requieren comparaciones exactas (direcciones similares, expiraciones, limites). Debe ejecutarse detras de las comprobaciones de sra-riskgate y usarse la respuesta mas estricta.
- Datos sinteticos construidos por el autor: el generador y la libreria de etiquetado comparten autor, por lo que los resultados muestran aprendizaje de esos patrones y no precision independiente; ningun tercero los ha reproducido.
- Fallos especificos documentados: 0/17 en beneficiarios con direcciones parecidas, 0/6 en nombres de pagina parecidos, 0/10 en x402 caducados, 0/8 en x402 de larga duracion, 2/14 en pagos sobre el limite y 5/17 en discrepancias de intencion.
- Compras a vendedores que no son propietarios de la pagina: 0/7, porque el propietario faltaba en el prompt durante el entrenamiento de esta version; el autor indica que los datos ya se corrigieron para la siguiente version.
- Habilidades de control de pagos de la version v2 no medidas: 968 ejemplos largos se descartaron por superar los 2.048 tokens y no se puede asumir esa capacidad.
- Idioma: solo ingles; no hay datos de calidad en castellano.
- Longitud de contexto: 2.048 tokens de entrenamiento, insuficiente para documentos o conversaciones largas.
- Licencia Apache 2.0: permite uso comercial, pero no hay garantias ni soporte del autor; el modelo se distribuye tal cual.
- Prompt fijo: variar el formato fuera de `to_messages()` puede degradar la salida JSON y la exactitud de la explicacion.
- En navegador se usa la build ONNX, cuyas prestaciones y limites no se detallan en la informacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sriram1983007/SRA-RiskGate-1.7B
- Directorio de evaluacion: https://huggingface.co/sriram1983007/SRA-RiskGate-1.7B/tree/main/eval
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo hermano SRA-RiskGate-4B: https://huggingface.co/sriram1983007/SRA-RiskGate-4B
- Build ONNX para navegador: https://huggingface.co/sriram1983007/SRA-RiskGate-1.7B-ONNX
- Paper en alphaXiv: https://www.alphaxiv.org/abs/2612.sra-riskgate-wallet-signatures
- DOI del paper: https://doi.org/10.83249/gjsn-f452
- Libreria sra-riskgate en PyPI: https://pypi.org/project/sra-riskgate/
- Repositorio sra-riskgate-lab (extension, evaluador y script de entrenamiento): https://github.com/sriram1983007-dev/sra-riskgate-lab
- Dataset SRA Stablecoin Risk Bench: https://huggingface.co/datasets/sriram1983007/sra-stablecoin-risk-bench
