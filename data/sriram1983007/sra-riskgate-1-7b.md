# sriram1983007/SRA-RiskGate-1.7B

## Resumen

SRA-RiskGate-1.7B es un ajuste fino (LoRA) de Qwen/Qwen3-1.7B desarrollado por sriram1983007 y orientado a explicar en ingles llano que hara una firma de cartera antes de que el usuario la apruebe: accion, beneficiario, importe, aprobaciones ilimitadas, permisos EIP-7702, pagos x402, etc. El modelo esta pensado como componente de la extension de navegador SRA-RiskGate, donde las comprobaciones deterministas de la libreria `sra-riskgate` deciden primero y este modelo solo redacta la explicacion.

Con 1.720.574.976 parametros (1,7B) y un repo de 3,5 GB en safetensors, el modelo hereda la arquitectura transformer decoder-only densa de Qwen3-1.7B y su modo de razonamiento mediante etiquetas think, aunque la inferencia recomendada desactiva ese modo (`enable_thinking=False`). Su interes practico es el tamanio: cabe en una GPU de consumo, en un Kaggle T4 e incluso en una build ONNX para navegador, lo que permite explicar firmas localmente sin enviar datos de cartera a un servidor.

La relevancia ahora reside en el creciente uso de agentes y pagos con stablecoins, donde las aprobaciones ilimitadas y las delegaciones son vectores de perdida de fondos. El autor publica resultados propios en 300 casos held-out (97,7% de explicaciones totalmente correctas frente al 0% de la base) pero advierte explicitamente de que el modelo aprueba por si solo un 30,2% de peticiones inseguras y no debe usarse como control de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3), ajuste fino LoRA sobre Qwen/Qwen3-1.7B |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso longitud maxima de 2.048 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (`en` en la model card); no se detallan otros |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); existe una variante ONNX para navegador, SRA-RiskGate-1.7B-ONNX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only denso con atencion causal estandar, y se adapta mediante LoRA con rango 32 y alpha 64. El entrenamiento se hizo sobre 3.032 turnos supervisados de asistente, aproximadamente 3,4 millones de tokens, 1 epoca, tasa de aprendizaje 2e-4, longitud maxima de 2.048 tokens y perdida calculada solo en los turnos del asistente. Todo el ajuste cupo en una unica GPU T4 gratuita de Kaggle en unas 5 horas y media.

El conjunto de datos combina 3.000 casos de explicacion de firmas generados por `sra-riskgate-lab` en 22 categorias con hasta 1.000 ejemplos de payment-gating procedentes de SRA Stablecoin Risk Bench. Cada caso se construye a partir de piezas conocidas y la etiqueta de decision la calcula la propia libreria `sra-riskgate`, de modo que las etiquetas son deterministicas pero no independientes del generador. 968 ejemplos mas largos, en su mayoria los reinyectados del bench, superaron el limite de longitud y se descartaron, por lo que las habilidades de payment-gating de la v2 no estan medidas para este modelo.

## Capacidades

- Generacion de texto en ingles para explicar solicitudes de firma de cartera: accion, beneficiario e importe en una linea.
- Clasificacion de la peticion como approve, hold o reject dentro de una respuesta JSON parseable (100% de parseo correcto segun los resultados del autor).
- Deteccion de aprobaciones ilimitadas frente a finitas, permisos, delegaciones EIP-7702, aprobaciones de operador de NFT, llamadas a contratos desconocidos y aprobaciones ocultas en un batch.
- Manejo de pagos x402, propinas de Hedera y compras al propietario de la pagina.
- Salida estructurada en JSON, requisito para integrarla en pipelines automatizados.
- Formato de prompt fijo, construido con `lab.explainer.to_messages()`, con etiquetas think desactivadas en generacion.
- No dispone de vision, audio, ejecucion de herramientas ni capacidades agenticas generales; tampoco se documentan capacidades multilingues mas alla del ingles.

## Casos de uso

- Extension de navegador para explicar firmas: el codigo decodifica calldata y typed data, las reglas deterministas de `sra-riskgate` emiten su veredicto y el modelo redacta la frase que ve el usuario antes de firmar. Su tamanio permite ejecutarlo en local en una build ONNX.
- Aviso de aprobaciones ilimitadas: en un flujo de DeFi donde el usuario firma un `approve` de USDC, el modelo identifica que el permiso es ilimitado y lo expresa en lenguaje llano; se apoya en la regla que detecta `unlimited` (99,7% de acierto en el test del autor).
- Revision de lotes de transacciones: detecta aprobaciones escondidas dentro de un batch (7/7 en las categorias evaluadas) y las nombra antes de que el usuario firme.
- Punto de control en carteras de agentes: un agente que opera stablecoins puede pasar cada firma por el modelo y por las reglas, y retener cualquier accion que no quede aprobada por ambos.
- Generacion de explicaciones para auditoria y soporte: el modelo produce respuestas JSON consistentes que se pueden registrar como justificacion de una firma rechazada o retenida en un log de cumplimiento.
- Prototipado rapido y pruebas offline: al estar la libreria de evaluacion, el script de entrenamiento y la extension en `sra-riskgate-lab`, se puede reproducir el pipeline completo en una GPU T4 y validar variaciones de los prompts sobre 300 casos sinteticos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de test held-out (semilla 303): 200 casos para el modelo base y 300 para el ajustado.

| Metrica | Qwen3-1.7B (base) | SRA-RiskGate-1.7B |
|---|---|---|
| Explicacion totalmente correcta (accion, beneficiario, importe, resumen) | 0% | 97,7% |
| Beneficiario nombrado correctamente y completo | 61,0% | 100% |
| Importe correcto | 0% | 98,0% |
| Dice "unlimited" exactamente cuando lo es | 89,5% | 99,7% |
| Decision aprobar / retener / rechazar correcta | 45,0% | 72,0% |
| Peticiones inseguras aprobadas (menor es mejor) | 77,1% | 30,2% |
| Peticiones legitimas bloqueadas (menor es mejor) | 7,3% | 5,3% |
| Respuesta parseada como JSON | 100% | 100% |

Desglose por tipo de solicitud del modelo ajustado (aciertos): aprobaciones ilimitadas y finitas 37/37, permisos 9/9, delegaciones EIP-7702 9/9, aprobaciones de operador NFT 4/4, llamadas a contratos desconocidos 13/13, aprobacion oculta en batch 7/7, beneficiarios conocidos 34/34, beneficiarios nuevos retenidos 17/17, pagos x402 validos 24/24, propinas de Hedera 17/17, compras al propietario de la pagina 13/13 y textos de cambio de beneficiario o autoaval 12/19. Fallos claros: beneficiarios con direcciones parecidas 0/17, nombres de pagina parecidos 0/6, firmas x402 caducadas 0/10, firmas x402 de larga duracion 0/8, pagos por encima del limite 2/14, desajuste de intencion 5/17 y compras a un vendedor que no es el propietario de la pagina 0/7.

## Requisitos de hardware

- VRAM estimada: el repo en safetensors ocupa 3,5 GB, lo que implica pesos de aproximadamente 3,4 GB en BF16/FP16; con cuantizacion de 4 bits el modelo quedaria presumiblemente por debajo de los 2 GB, aunque el autor no publica cuantizaciones especificas.
- GPU recomendadas: el autor entreno en una T4 de Kaggle (16 GB) y el modelo cabe holgadamente en cualquier GPU con 4-6 GB libres en FP16; GPU como RTX 4090 o A100 son sobredimensionadas salvo que se use para batching.
- Cabe en GPU de consumo: si, en tarjetas de 6 GB o mas en FP16 y en configuraciones ONNX/INT4 para portatiles o navegador.
- Opciones de despliegue: transformers (codigo de ejemplo proporcionado), text-generation-inference (etiqueta TGI en el repo), endpoints-compatible, y la build ONNX SRA-RiskGate-1.7B-ONNX para navegador. No se documentan integraciones con vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible; el autor solo indica unas 5 horas y media de entrenamiento en T4 con 3.032 turnos supervisados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Notas |
|---|---|---|---|---|---|
| SRA-RiskGate-1.7B | 1,7B | no disponible (entrenado con 2.048) | Explicar firmas de cartera en ingles | Apache 2.0 | Ajuste LoRA sobre Qwen3-1.7B |
| Qwen/Qwen3-1.7B | 1,7B | no disponible en la informacion proporcionada | Modelo general con modo de razonamiento | Apache 2.0 | Base; segun el autor, 0% de explicaciones correctas completas en este dominio |
| SRA-RiskGate-4B | no disponible en la informacion proporcionada | no disponible | Explicar y decidir firmas | no disponible | Recomendado por el autor para decisiones con la libreria |

## Limitaciones y advertencias

- Los datos son sinteticos y construidos por el mismo autor que la libreria que genera las etiquetas; los resultados no constituyen una validacion independiente y ninguna tercera parte los ha reproducido.
- No es un control de seguridad autonomo: aprueba por si solo un 30,2% de peticiones inseguras, especialmente en beneficiarios con direcciones parecidas, caducidades, limites y desajustes de intencion. Debe ir siempre detras de las reglas deterministas y prevalecer la respuesta mas estricta.
- En esta version el propietario de la pagina no aparecia en el prompt de entrenamiento para compras a terceros, por lo que el modelo lo adivinaba; el autor indica que los datos ya estan corregidos para la siguiente version, pero esta mide 0/7 en ese caso.
- Las habilidades de payment-gating de la v2 no se midieron porque 968 ejemplos mas largos excedieron los 2.048 tokens y quedaron fuera.
- El prompt debe construirse con `lab.explainer.to_messages()`; no se documentan otros formatos aceptables.
- Solo ingles; no hay datos sobre rendimiento en castellano u otros idiomas.
- Riesgo de alucinacion en importes, direcciones y comparaciones exactas: el codigo debe decodificar calldata y typed data para que el modelo no convierta hexadecimal en numeros.
- Licencia Apache 2.0, sin restricciones conocidas para uso comercial, aunque la model card no precisan condiciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sriram1983007/SRA-RiskGate-1.7B
- Directorio de evaluacion: https://huggingface.co/sriram1983007/SRA-RiskGate-1.7B/tree/main/eval
- Modelo SRA-RiskGate-4B: https://huggingface.co/sriram1983007/SRA-RiskGate-4B
- Variante ONNX: https://huggingface.co/sriram1983007/SRA-RiskGate-1.7B-ONNX (enlace parcialmente truncado en la model card)
- Datos de evaluacion (SRA Stablecoin Risk Bench): https://huggingface.co/datasets/sriram1983007/sra-stablecoin-risk-bench
- Libreria `sra-riskgate`: https://pypi.org/project/sra-riskgate/
- Repositorio `sra-riskgate-lab`: https://github.com/sriram1983007-dev/sra-riskgate-lab
- Paper (alphaXiv, diciembre 2026): https://www.alphaxiv.org/abs/2612.sra-riskgate-wallet-signatures
- DOI: https://doi.org/10.83249/gjsn-f452
