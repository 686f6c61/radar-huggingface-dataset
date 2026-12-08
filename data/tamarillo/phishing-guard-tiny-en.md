# Tamarillo/phishing-guard-tiny-en

## Resumen

Tamarillo/phishing-guard-tiny-en es un clasificador binario de texto en ingles disenado para detectar phishing, URL maliciosas y un vector de ataque que el autor denomina AgentPhishing (manipulacion de agentes LLM mediante contenido inyectado en correos, URLs o salidas de herramientas). Lo desarrolla Tamarillo y se construye sobre el encoder jhu-clsp/ettin-encoder-32m, de arquitectura ModernBERT, con 32.031.746 parametros totales y un contexto nativo de 8.192 tokens mediante RoPE. Su proposito es actuar como guardrail ligero en pipelines de seguridad de correo, navegacion y agentes, con etiquetas binarias exactas (0 = benign, 1 = phishing).

La relevancia del modelo esta en su relacion tamano/latencia: con solo 32 millones de parametros y una exportacion ONNX FP32 de 128,38 MB, alcanza 9,62 ms por inferencia a 64 tokens y 30,86 ms a 256 tokens en una CPU Intel Xeon de 4 hilos. Esto lo situa en el rango de filtros ejecutables en el borde (navegador, pasarela de correo, contenedor sidecar) sin GPU, algo poco habitual en clasificadores de seguridad con ventanas de contexto largas.

El modelo se distribuye con licencia Apache-2.0, soporta unicamente ingles y se entrena por destilacion desde un profesor interno mmBERT-base, combinando destilacion de caracteristicas en la penultima capa (768 dimensiones) y destilacion de logits. Incluye calibracion por modalidad en calibration.json y una exportacion ONNX con paridad total respecto a FP32 verificada a 512 y 2.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (base jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 32.031.746 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens nativos (RoPE) |
| Tipos de cuantizacion | FP32 (ONNX exportado); no se documentan otras precisiones en la informacion disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (onnx/model.onnx, 128,38 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32 millones de parametros derivado de jhu-clsp/ettin-encoder-32m, con atencion por RoPE que le permite sostener 8.192 tokens de contexto sin truncamiento en la mayoria de correos corporativos. La cabeza de clasificacion es binaria con mapeo fijo id2label = {0: "benign", 1: "phishing"}, lo que facilita el reemplazo directo en pipelines existentes sin reentrenar la capa de salida.

El entrenamiento combina destilacion de conocimiento desde un profesor interno mmBERT-base: destilacion de caracteristicas en la penultima capa (768 dimensiones) mas destilacion de logits. Los datos provienen de cuatro corpus publicos (Tamarillo/agent-phishing-scam-2026, flwrlabs/fed-phishing-urls, pirocheto/phishing-url y kudzaiprichard/aura-phishing-email-corpus) y se aplico descontaminacion por SHA-256 sobre texto normalizado para eliminar duplicados exactos entre splits de entrenamiento y evaluacion. El autor advierte que el hashing exacto no garantiza la ausencia de plantillas casi duplicadas en corpus publicos de correo y URL. Se incluye calibracion por modalidad (calibration.json) con escalado de temperatura, aunque las metricas F1@0.50 y FPR@0.50 publicadas se calculan sobre probabilidades softmax sin calibrar.

## Capacidades

- Clasificacion binaria de phishing en correos electronicos, con soporte de contexto largo (hasta 8.192 tokens) para hilos corporativos completos.
- Deteccion de URL maliciosas y de dominios de suplantacion.
- Deteccion de AgentPhishing: contenido hostil incrustado en salidas de herramientas o en texto que consume un agente LLM.
- Etiquetas binarias exactas (benign/phishing) que permiten su uso como drop-in en sistemas existentes.
- Exportacion ONNX con paridad numerica total respecto a FP32 (max |delta p| = 0,00000 a 512 y 2.048 tokens).
- Calibracion por modalidad incluida para ajustar umbrales en produccion.
- No soporta tool calling, function calling, generacion de texto ni capacidades multimodales: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de correo entrante en pasarelas SMTP: el modelo clasifica el cuerpo completo del mensaje con contexto de hasta 8.192 tokens, lo que permite evaluar hilos con historial citado sin truncar, y su latencia de 30,86 ms a 256 tokens en CPU de 4 hilos lo hace viable por mensaje en un servidor sin GPU.
- Guardrail de navegacion en el borde: integrado en una extension de navegador o proxy, clasifica URLs y fragmentos de pagina en 9,62 ms a 64 tokens, con un modelo ONNX de 128,38 MB que cabe en memoria de un portatil.
- Proteccion de agentes LLM frente a inyeccion de contenido: antes de que un agente ejecute una accion basada en la salida de una herramienta o en un correo leido, el clasificador etiqueta el texto como phishing o benigno y bloquea la cadena si supera el umbral calibrado.
- Moderacion de correo transaccional: el modelo se evaluo especificamente contra falsos positivos en correos transaccionales benignos (facturas, confirmaciones), un punto critico para no romper flujos de negocio; en la muestra sintetica en ingles alcanza un FPR del 7,1% (1 de 14), muy por debajo del 71,4% (10 de 14) de cybersectony.
- Deteccion de phishing en hilos largos: en la suite long_tail (carga maliciosa colocada mas alla de 512 tokens, p50 = 4.730 caracteres) obtiene AUC 1,0000 en la muestra en ingles, lo que lo hace adecuado para correos corporativos con mucho texto citado donde los clasificadores de 512 tokens truncan la evidencia.
- Enriquecimiento de alertas SOC: como clasificador previo de bajo coste, filtra y prioriza correos y URLs antes de enviarlos a analisis mas caros (sandbox, analisis de adjuntos), reduciendo el volumen que llega a las herramientas pesadas.
- Clasificacion en entornos air-gapped o con requisitos de privacidad: al ser Apache-2.0 y ejecutable en CPU, puede desplegarse on-premise sin dependencias de API externas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el 4-Suite Strict Zero-Touch OOD Phishing Benchmark, media macro no ponderada, n = 3.931:

| Metrica | Valor |
|---|---|
| 4-Suite Zero-Touch OOD ROC-AUC | 0,91085 |
| 4-Suite Zero-Touch OOD F1 (@0,50, logits crudos) | 0,75656 |
| 4-Suite Zero-Touch OOD Oracle F1* (umbral optimo por suite en [0,02, 0,98]) | 0,84478 |

Resultados por subconjunto citados en la model card:

| Subconjunto | Metrica | Valor |
|---|---|---|
| ood_phi4_multilingual_2026, rebanada sintetica en ingles (n = 82) | ROC-AUC | 0,9958 |
| ood_phi4_multilingual_2026, rebanada sintetica en ingles (n = 82) | F1@0,50 | 0,9610 |
| ood_phi4_multilingual_2026, benign_transactional en ingles (n = 14) | FPR@0,50 | 7,1% (1/14) |
| ood_long_context_tail, cola en ingles (n = 43) | ROC-AUC | 1,0000 |

Comparativa de latencia declarada (Intel Xeon, 4 hilos, ONNX FP32): 9,62 ms a 64 tokens y 30,86 ms a 256 tokens, aproximadamente 2,0 veces mas rapido que cybersectony 67M. No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo FP32 ocupa 128,38 MB en ONNX y el repositorio completo pesa 0,3 GB.
- GPU recomendadas: cualquiera con al menos 1 GB de VRAM si se desea acelerar (RTX 3060 en adelante, A100, H100), aunque el caso de uso principal es CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos de borde y navegadores mediante ONNX Runtime.
- Opciones de despliegue: transformers (>= 4.48.0) con pipeline de text-classification, ONNX Runtime, Text Embeddings Inference (tag text-embeddings-inference), endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM, que estan orientados a modelos generativos.
- Latencia declarada en CPU: 9,62 ms a 64 tokens y 30,86 ms a 256 tokens en Intel Xeon de 4 hilos con FP32 ONNX. No se publica throughput agregado ni latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | 4-OOD AUC | FPR transaccional en ingles | Licencia | Notas |
|---|---|---|---|---|---|---|
| Tamarillo/phishing-guard-tiny-en | 32,0 M | 8.192 | 0,91085 | 7,1% (1/14) | Apache-2.0 | Solo ingles, ONNX FP32, 9,6 ms a 64 tok |
| Tamarillo/phishing-guard-small | no disponible | no disponible | no disponible | 0,7% (1/140) en 10 idiomas | no disponible | Multilingue, recomendado para trafico no ingles |
| cybersectony (clasificador de phishing) | 67 M | no disponible | no disponible | 71,4% (10/14) | no disponible | Aproximadamente 2 veces mas lento en CPU que tiny-en |
| Horizon-Labs (cabeza de 3 clases) | no disponible | no disponible | no disponible | no disponible | no disponible | Clases legitimate/spam/fraud; penalizado a umbral fijo 0,50 por no ser binario |

Los datos de comparacion proceden de la propia model card del autor; no se dispone de evaluaciones independientes.

## Limitaciones y advertencias

- Solo soporta ingles: en la suite de 10 idiomas (90% no ingles), su FPR en correos transaccionales benignos sube al 38,6% (54/140), frente al 0,7% de la variante small. No es adecuado para trafico multilingue.
- Riesgo de falsos positivos en correos transaccionales benignos incluso en ingles (7,1% en la muestra sintetica de 14 ejemplos, tamano muy reducido); conviene calibrar el umbral con datos propios antes de produccion.
- Las metricas publicadas son declaradas por el autor y no verificadas (verified: false en el model-index).
- La descontaminacion por SHA-256 exacto no descarta plantillas casi duplicadas entre corpus publicos, lo que puede inflar ligeramente las metricas de generalizacion.
- La media macro de 4 suites otorga un 50% de peso a dos suites sinteticas pequenas generadas por Phi-4-mini (31,5% de las filas), lo que puede distorsionar la comparacion con modelos evaluados en otras distribuciones.
- Las cifras F1@0,50 y FPR@0,50 usan probabilidades sin calibrar; para produccion debe aplicarse calibration.json y elegir umbral segun el coste relativo de falsos positivos y falsos negativos.
- Es un clasificador, no un generador: no razona, no sigue instrucciones ni ejecuta herramientas; su valor esta exclusivamente en la etiqueta binaria.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos de los evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/phishing-guard-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset Tamarillo/agent-phishing-scam-2026: https://huggingface.co/datasets/Tamarillo/agent-phishing-scam-2026
- Dataset flwrlabs/fed-phishing-urls: https://huggingface.co/datasets/flwrlabs/fed-phishing-urls
- Dataset pirocheto/phishing-url: https://huggingface.co/datasets/pirocheto/phishing-url
- Dataset kudzaiprichard/aura-phishing-email-corpus: https://huggingface.co/datasets/kudzaiprichard/aura-phishing-email-corpus
- Dataset Dizzzy0x00/LLMGen-Phishing-Email-Dataset: https://huggingface.co/datasets/Dizzzy0x00/LLMGen-Phishing-Email-Dataset
- Dataset zefang-liu/phishing-email-dataset: https://huggingface.co/datasets/zefang-liu/phishing-email-dataset
- Variante multilingue: https://huggingface.co/Tamarillo/phishing-guard-small
