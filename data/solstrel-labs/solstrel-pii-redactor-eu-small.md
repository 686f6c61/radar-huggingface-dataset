# Solstrel-Labs/solstrel-pii-redactor-eu-small

## Resumen

`Solstrel-Labs/solstrel-pii-redactor-eu-small` es un modelo de clasificación de tokens (token-classification) especializado en detección y pseudonimización de datos personales (PII) y secretos en textos empresariales. Lo desarrolla Solstrel-Labs y se distribuye bajo licencia Apache-2.0 sin restricciones de acceso. Está construido sobre el backbone `jhu-clsp/mmBERT-small`, un transformer encoder multilingüe de arquitectura ModernBERT, y cuenta con 35,7 millones de parámetros totales (34,4 MB en ONNX INT8).

El modelo resuelve un problema concreto de cumplimiento normativo: identificar entidades sensibles (nombres, direcciones, cuentas bancarias, correos, identificadores fiscales, secretos y credenciales) en seis idiomas europeos (inglés, alemán, francés, español, italiano y neerlandés) con inferencia en CPU de baja latencia, sin llamadas a APIs externas. Su relevancia actual radica en que ofrece una alternativa ligera y de licencia permisiva frente a modelos mucho más grandes y con licencias no comerciales, con un consumo de ~10 ms por documento en CPU y un modo de salida temprana que reduce la latencia a ~3,6 ms en documentos limpios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base `jhu-clsp/mmBERT-small` |
| Parametros totales | 35.766.203 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX); pesos originales en safetensors |
| Idiomas soportados | en, de, fr, es, it, nl |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, inicializado desde `jhu-clsp/mmBERT-small` y ajustado para la tarea de clasificación de tokens con 29 entidades canónicas de PII y secretos. La arquitectura ModernBERT incorpora atención con rotación posicional (RoPE), capas de atención alternas local/global y un diseño optimizado para secuencias largas, lo que permite procesar documentos empresariales con un coste computacional reducido en CPU. El modelo incluye una optimización propietaria denominada Split-Graph L4 Early-Exit, que permite salir anticipadamente en capas tempranas cuando el documento no contiene entidades sensibles.

El ajuste fino se realizó sobre una mezcla de datasets: `nvidia/Nemotron-PII`, `gretelai/gretel-pii-masking-en-v1`, `gretelai/synthetic_pii_finance_multilingual` y `nekomimi-llc/egemma-pii-secrets-synthetic`, complementados con `google-research-datasets/mbpp` como conjunto de negativos de código Python para reducir falsos positivos en código fuente. No se especifica el número total de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO (no aplicables en un modelo de clasificación de tokens). Las emisiones estimadas de CO2eq del ajuste fino son de 22,0 kg, calculadas a partir del TDP de GPU en la nube (1x NVIDIA L4 / A100) y la duración del entrenamiento.

## Capacidades

- Detección de entidades PII en 29 categorías canónicas (nombres, direcciones, correos, teléfonos, cuentas bancarias, identificadores fiscales, documentos de identidad, etc.).
- Detección de secretos y credenciales en texto y código fuente.
- Pseudonimización con mapa de restauración (`restore_map`) para reemplazar entidades por marcadores tipados (`<PERSON_1>`, `<EMAIL_1>`, etc.).
- Clasificación de tokens multilingüe en seis idiomas europeos (en, de, fr, es, it, nl).
- Inferencia en CPU sin PyTorch mediante el paquete `solstrel-pii` y ONNX Runtime.
- Salida temprana (Split-Graph L4 Early-Exit) para documentos sin entidades sensibles.
- Compatible con el pipeline `token-classification` de `transformers` con `aggregation_strategy="simple"`.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo de clasificación, no generativo).
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Redacción de PII en atención al cliente: el modelo detecta nombres, correos y teléfonos en conversaciones multi-turno en seis idiomas y los sustituye por marcadores tipados antes de almacenar o enviar los transcripts a sistemas externos, cumpliendo con GDPR sin exponer datos personales.
- Cumplimiento GDPR en pipelines documentales: integrado como paso previo a la indexación en motores de búsqueda o RAG, el modelo pseudonimiza documentos antes de que lleguen a un LLM o a un almacén vectorial, reduciendo el riesgo de fuga de datos personales.
- Detección de secretos en repositorios de código: gracias a su tasa de falsos positivos del 0 % en código Python real (MBPP test, 250 funciones), puede ejecutarse en hooks de pre-commit o en CI/CD para bloquear commits que contengan credenciales, claves API o tokens.
- Cumplimiento HIPAA y PCI-DSS en entornos sanitarios y financieros: el modelo identifica identificadores de paciente, números de tarjeta y cuentas bancarias en documentos en inglés y alemán, permitiendo anonimizar registros antes de compartirlos con terceros.
- Gateway de alta concurrencia en CPU: con ~10 ms de latencia por documento y 34,4 MB de huella en disco, puede desplegarse en contenedores sin GPU para filtrar PII en tiempo real en APIs de entrada de datos.
- Localización y reentrenamiento rápido: el repositorio incluye un notebook de Colab para ajustar el modelo a nuevos idiomas o dominios en 5 minutos, lo que permite adaptarlo a jurisdicciones o sectores específicos sin infraestructura de entrenamiento pesada.
- Evaluación de datos propios: el notebook de benchmark en CPU permite medir el rendimiento del modelo sobre datasets internos antes de adoptarlo en producción.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index son los siguientes:

| Benchmark | Metrica | Valor |
|---|---|---|
| `ai4privacy/pii-masking-300k` (validation, zero-shot, 29 entidades) | Zero-Shot PII F1 (%) | 76,14 |
| `ai4privacy/pii-masking-300k` (validation, zero-shot, 29 entidades) | Zero-Shot PII F2 (%) | 71,85 |
| `ai4privacy/pii-masking-300k` (validation, zero-shot, 29 entidades) | Zero-Shot Typed Span F1 (%) | 67,66 |
| `google-research-datasets/mbpp` (test, 250 funciones Python) | Code False-Positive Rate (%) | 0,00 |

La model card añade comparativas adicionales frente a `iiiorg/piiranha-v1` (1.120 MB, CC-BY-NC-ND):

| Suite | solstrel-pii-redactor-eu-small (34,4 MB, Apache-2.0) | iiiorg/piiranha-v1 (1.120 MB, CC-BY-NC-ND) |
|---|---|---|
| Zero-Shot `ai4privacy-300k` PII F1 / F2 | 76,1 % / 71,9 % | — / 64,7 % |
| Zero-Shot `ai4privacy-300k` Typed Span F1 | 67,7 % | — |
| Real Python Code FPR (`mbpp` test, 250 fns) | 0,00 % (0/250) | 3,20 % (8/250) |
| Enterprise Multilingual & Secrets Probes | 36/37 (0/6 decoy FP) | 25/37 (1/6 decoy FP) |
| Held-Out 6-Lang PII F1 / Recall | 97,1 % / 96,1 % | — |
| Blind 6-Lang EU Critical-Tier Recall | 98,0 % | — |
| Enterprise Hard-Negative Doc FPR (579 docs) | 0,17 % (100 % L4 early exit) | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime INT8 (34,4 MB en disco).
- GPU recomendadas: no aplica para el caso de uso principal; opcionalmente puede ejecutarse en cualquier GPU con CUDA si se usa la versión PyTorch/safetensors.
- Cabe en cualquier consumer GPU y en CPU de gama baja; el modelo ocupa 34,4 MB en formato INT8 ONNX.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), ONNX Runtime mediante el paquete `solstrel-pii`, y cualquier runtime compatible con ONNX (incluido llama.cpp no aplica por ser encoder, no decoder).
- Latencia y throughput estimados: ~10,4 ms por documento con longitud L=64 en CPU; ~3,6 ms en documentos limpios gracias a la salida temprana L4. No se especifica throughput en lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento PII | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Solstrel-Labs/solstrel-pii-redactor-eu-small` | 35,6 M | No disponible | F1 76,1 % zero-shot; FPR 0 % en codigo | Apache-2.0 | Hugging Face, sin gate |
| `iiiorg/piiranha-v1` | No disponible (1.120 MB en disco) | No disponible | F2 64,7 % zero-shot; FPR 3,2 % en codigo | CC-BY-NC-ND | Hugging Face |
| `Solstrel-Labs/solstrel-pii-redactor-eu-pro` | 85,4 M | No disponible | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| `Solstrel-Labs/solstrel-pii-redactor-eu-nano` | 10,8 M | No disponible | No disponible en esta ficha | Apache-2.0 | Hugging Face |

El modelo `small` se posiciona como la opción equilibrada de la familia Solstrel: frente al `pro` (85,4 M, 82 MB, ~19 ms) ofrece menor latencia y huella, y frente al `nano` (10,8 M, 10,5 MB, ~3,5 ms) ofrece mayor recall multilingüe. Frente a `iiiorg/piiranha-v1`, destaca por su licencia Apache-2.0 (frente a CC-BY-NC-ND, que impide uso comercial), su menor tamaño (34,4 MB frente a 1.120 MB) y su tasa de falsos positivos nula en código Python.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible; al ser un modelo entrenado sobre datasets sintéticos y de PII, puede heredar sesgos de esos conjuntos en la distribución de entidades por idioma.
- Riesgo de alucinación: al ser un modelo de clasificación de tokens, no genera texto; el riesgo se limita a falsos positivos (marcar como PII texto que no lo es) y falsos negativos (no detectar entidades sensibles). La tasa de falsos positivos en documentos empresariales duros es del 0,17 % sobre 579 documentos.
- Limitaciones de contexto o idioma: el modelo está entrenado y evaluado explícitamente en seis idiomas (en, de, fr, es, it, nl). No cubre polaco, nórdicos, checo, Europa del Este ni lenguas CJK; en esos idiomas el rendimiento no está garantizado. La longitud máxima de contexto no está especificada en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución. No obstante, la pseudonimización con `restore_map` no equivale a anonimización legal según las directrices EDPB 01/2025: el texto transformado sigue siendo dato personal pseudonimizado bajo GDPR.
- Caveats para producción: el modelo no sustituye una revisión legal de cumplimiento; la salida temprana L4 puede reducir el recall en documentos con entidades poco frecuentes si se activa de forma agresiva. Se recomienda validar con el notebook de benchmark sobre datos propios antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-pii-redactor-eu-small
- GitHub: https://github.com/Solstrel-Labs/solstrel-pii-redactor-eu
- Demo interactiva (Space): https://huggingface.co/spaces/Solstrel-Labs/solstrel-pii-redactor-eu-demo
- Notebook de benchmark en CPU: https://colab.research.google.com/github/Solstrel-Labs/solstrel-pii-redactor-eu/blob/main/notebooks/benchmark_my_data.ipynb
- Notebook de localización y reentrenamiento: https://colab.research.google.com/github/Solstrel-Labs/solstrel-pii-redactor-eu/blob/main/notebooks/localize_and_finetune.ipynb
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo hermano Pro: https://huggingface.co/Solstrel-Labs/solstrel-pii-redactor-eu-pro
- Modelo hermano Nano: https://huggingface.co/Solstrel-Labs/solstrel-pii-redactor-eu-nano
- Dataset de evaluación: https://huggingface.co/datasets/ai4privacy/pii-masking-300k
- Dataset de evaluación de código: https://huggingface.co/datasets/google-research-datasets/mbpp
