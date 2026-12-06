# Project-Bastion/phishing-email-classifier

## Resumen

`phishing-email-classifier` es un clasificador binario de correos electrónicos de phishing desarrollado por Project-Bastion. Se construye sobre `distilroberta-base` (arquitectura transformer encoder con 82,1 millones de parámetros totales) y se distribuye con licencia Apache-2.0. El modelo recibe el asunto y el cuerpo del correo y devuelve una puntuación de tipo logit margin (phishing menos legítimo) que permite ajustar el umbral según la tolerancia a falsos positivos de cada organización.

El problema que aborda es el filtrado automático de correo fraudulento y de ingeniería social en inglés. Su relevancia actual radica en dos factores: por un lado, ofrece una tasa de falsos positivos muy baja en el umbral por defecto (0,2 % en CEAS_08, 0,3 % en TREC_07 y 0,1 % en locuoco) frente a modelos abiertos ampliamente descargados; por otro, incluye pesos ONNX en fp32 e int8 que permiten ejecución en CPU o directamente en el navegador mediante transformers.js, sin enviar el contenido del correo a un servidor.

Con solo 87 descargas y 0 likes en el momento de la consulta, es un modelo reciente (creado en noviembre de 2026) y de nicho, pero su enfoque en despliegue ligero y en detección de phishing generado por LLM lo hace interesante para equipos de seguridad que quieran un filtro previo local y de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilRoBERTa, 6 capas, destilación de RoBERTa-base) |
| Parametros totales | 82.119.938 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncado en el preprocesado de la model card) |
| Tipos de cuantizacion | int8 weight-only (ONNX, 86 MB), fp32 (ONNX, 329 MB), safetensors fp32 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo es un `DistilRoBERTaForSequenceClassification` con dos etiquetas (0 = legítimo, 1 = phishing). La cabeza de clasificación se entrena sobre el encoder destilado de RoBERTa, que conserva el tokenizador BPE de RoBERTa y la arquitectura de atención estándar. La entrada se construye concatenando asunto y cuerpo separados por un salto de línea y truncando a 256 tokens.

El entrenamiento utiliza los splits de entrenamiento de varios corpus públicos de phishing y spam: CEAS_08, TREC_05/06/07, Nazario, fraude nigeriano, SpamAssassin, Enron, Ling, locuoco (300.000 correos, licencia MIT) y LLMGen-Phishing-Email-Dataset (phishing generado por LLM, Apache-2.0), según los créditos de la model card. No se documentan en la información disponible el número exacto de tokens de entrenamiento, la composición porcentual del dataset ni si se aplicaron técnicas de RLHF o DPO; al tratarse de un clasificador, lo habitual sería fine-tuning supervisado con entropía cruzada, pero este dato no está confirmado. La innovación técnica destacable no está en la arquitectura sino en el empaquetado: exportación ONNX con cuantización int8 que mantiene las mismas decisiones que PyTorch en 315 correos verificados, con una diferencia máxima de margen de 0,63.

## Capacidades

- Clasificación binaria de correo electrónico en phishing o legítimo a partir de asunto y cuerpo.
- Detección de phishing escrito por LLM: obtiene 0,9968 de AUROC en LLMGen-Phishing-Email-Dataset, donde los modelos comparados caen por debajo de 0,70.
- Puntuación continua (logit margin) que permite ajustar el umbral para priorizar recall o precisión según el coste de los falsos positivos.
- Ejecución en CPU y en navegador mediante transformers.js y ONNX int8, sin servidor ni transferencia de datos.
- Capacidad multilingüe: no disponible; solo inglés.
- Tool calling / function calling: no disponible (no es un modelo generativo).
- Razonamiento multi-paso o modo thinking: no disponible.
- Visión, audio o análisis de adjuntos: no disponible; el modelo solo procesa texto y no examina URLs, cabeceras ni archivos adjuntos.

## Casos de uso

- Filtro previo en pasarelas de correo: el modelo se ejecuta en CPU con ONNX int8 (86 MB) como primera capa de clasificación antes de un motor antispam más pesado, reduciendo el volumen que llega a análisis costosos. Su tasa de falsos positivos del 0,2–0,3 % en el umbral por defecto es adecuada para no bloquear correo legítimo de forma masiva.
- Extensión de cliente de correo o webmail: al ejecutarse en el navegador con transformers.js, permite avisar al usuario de un correo sospechoso sin que el contenido salga del dispositivo, lo que encaja con requisitos de privacidad y RGPD.
- Detección de campañas de phishing generado por IA: la ventaja frente a modelos clásicos en LLMGen-Phishing-Email-Dataset (0,9968 frente a 0,69 y 0,51 de los comparados) lo hace útil en organizaciones que ya observan correos redactados por modelos generativos.
- Triaje en SOC y bandejas de reporte: integrado en un pipeline que reciba correos reportados por usuarios, el logit margin permite ordenar por riesgo y priorizar la revisión manual de los casos con mayor margen.
- Enriquecimiento de datasets de seguridad: sirve para etiquetar automáticamente grandes volúmenes de correo histórico y construir corpus de entrenamiento o de evaluación para otros detectores.
- Filtrado en entornos con recursos limitados: al caber en CPU y en 86 MB, puede desplegarse en contenedores pequeños, dispositivos edge o funciones serverless sin GPU, con la latencia propia de un encoder de 6 capas sobre 256 tokens.
- Capa de defensa en profundidad: combinado con reglas de SPF/DKIM/DMARC y análisis de URLs, aporta la señal de contenido textual que las cabeceras no capturan.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (AUROC; recall al 1 % de falsos positivos entre paréntesis). No verificados de forma independiente.

| Benchmark (correos) | phishing-email-classifier | cybersectony v2.4.1 | ptouch cyber207 |
|---|---|---|---|
| CEAS_08 (3.392) | 0,9999 (0,998) | 0,9847 (0,610) | 0,9669 (0,499) |
| TREC_05 (5.450) | 0,9995 (0,990) | 0,9856 (0,837) | 0,9553 (0,666) |
| TREC_06 (1.607) | 0,9990 (0,980) | 0,9860 (0,812) | 0,9445 (0,576) |
| TREC_07 (5.235) | 0,9996 (0,998) | 0,9630 (0,608) | 0,8906 (0,470) |
| Nazario (299) | 0,9995 (0,987) | 0,9317 (0,081) | 0,9079 (0,169) |
| Nigerian fraud (649) | 1,0000 (1,000) | 0,9897 (0,879) | 0,9940 (0,968) |
| SpamAssassin (565) | 0,9987 (0,963) | 0,9976 (0,951) | 0,9996 (0,982) |
| Enron (3.004) | 0,9997 (0,996) | 0,9995 (0,994) | 0,9914 (0,866) |
| Ling (284) | 0,9967 (0,957) | 0,9980 (0,978) | 1,0000 (1,000) |
| locuoco phish vs ham (16.529) | 1,0000 (1,000) | 0,9686 (0,568) | 0,9457 (0,057) |
| LLMGen-Phishing (676) | 0,9968 (0,996) | 0,6948 (0,089) | 0,5147 (0,052) |
| zefang-liu (17.236) | 0,9991 (0,979) | 0,9998 (0,998) | 0,9884 (0,866) |

Tasa de falsos positivos en correo legítimo al umbral por defecto: 0,2 % (CEAS_08), 0,3 % (TREC_07) y 0,1 % (locuoco), frente a 10,2 %, 10,2 % y 18,5 % del modelo de cybersectony. El autor advierte que el modelo se entrenó con los splits de entrenamiento de la mayoría de estos corpus, por lo que parte de la ventaja es in-domain; zefang-liu es el único benchmark sin esa ventaja y ahí queda 0,0007 por debajo de cybersectony.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (82 M de parámetros, aproximadamente 329 MB de pesos ONNX más activaciones); unos 86 MB con ONNX int8.
- GPU recomendadas: no requiere GPU; cualquier GPU con al menos 1 GB de memoria (GTX 1050, RTX 3050, T4) es suficiente. Para lotes grandes, una T4 o A10 bastan.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch), onnxruntime, transformers.js en navegador, Text Embeddings Inference (etiqueta `text-embeddings-inference`), y servidores de inferencia estándar compatibles con transformers. vLLM y llama.cpp no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma medida. Por el tamaño (6 capas, 256 tokens) se espera latencia de milisegundos por correo en CPU y throughput alto en GPU por lotes, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AUROC CEAS_08 | AUROC LLMGen | Licencia | Descargas |
|---|---|---|---|---|---|---|
| Project-Bastion/phishing-email-classifier | 82,1 M | 256 tokens | 0,9999 | 0,9968 | Apache-2.0 | 87 |
| cybersectony/phishing-email-detection-distilbert_v2.4.1 | no disponible | no disponible | 0,9847 | 0,6948 | no disponible | 312k |
| ptouch/phishing-distilbert-cyber207 | no disponible | no disponible | 0,9669 | 0,5147 | no disponible | 248k |

La comparativa se limita a los dos modelos incluidos en la model card; no se dispone de datos de otros clasificadores de phishing abiertos en la información proporcionada. La ventaja principal del modelo de Project-Bastion es la combinación de AUROC alto con un recall muy superior al 1 % de falsos positivos y un empaquetado ONNX int8 listo para navegador; su desventaja es la menor madurez (pocas descargas, sin verificación independiente) y el posible sesgo in-domain en los benchmarks.

## Limitaciones y advertencias

- Solo procesa texto en inglés y únicamente los primeros 256 tokens; correos largos o en otros idiomas quedan fuera de su alcance.
- No analiza URLs, cabeceras, adjuntos ni metadatos de remitente, que son señales clave en phishing real; debe combinarse con otras capas.
- Riesgo de sesgo in-domain: el modelo se entrenó con los splits de entrenamiento de casi todos los corpus de evaluación, por lo que las cifras de la tabla pueden sobreestimar el rendimiento en correo nuevo. El autor lo reconoce y señala zefang-liu como el único benchmark limpio.
- Queda por detrás de cybersectony en zefang-liu y Ling, y de ptouch en SpamAssassin y Ling; conviene validar con correo propio y ajustar el umbral.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea: un falso negativo deja pasar phishing y un falso positivo bloquea correo legítimo; el umbral debe calibrarse según el coste de cada error.
- Licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento tienen licencias variadas (MIT, Apache-2.0, CC-BY-4.0); zefang-liu (LGPL-3.0) se usó solo para evaluación, según la model card.
- Modelo muy reciente y con poca tracción (87 descargas, 0 likes); no hay verificación independiente de los resultados ni auditoría de sesgos publicada.
- La etiqueta `inference: false` en la model card indica que la inferencia alojada en Hugging Face no está habilitada; hay que desplegarlo por cuenta propia o usar el Space de demostración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Project-Bastion/phishing-email-classifier
- Demo en navegador (Space): https://huggingface.co/spaces/Project-Bastion/phishing-email-classifier-demo
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
- Dataset locuoco: https://huggingface.co/datasets/locuoco/the-biggest-spam-ham-phish-email-dataset-300000
- Dataset LLMGen: https://huggingface.co/datasets/Dizzzy0x00/LLMGen-Phishing-Email-Dataset
- Corpus curados de Champa, Rabbi y Zibran (2023), Zenodo: https://doi.org/10.5281/zenodo.8339691
- Corpus vía kudzaiprichard: https://huggingface.co/datasets/kudzaiprichard/aura-phishing-email-corpus
- Dataset zefang-liu (solo evaluación): https://huggingface.co/datasets/zefang-liu/phishing-email-dataset
- Modelo comparado cybersectony: https://huggingface.co/cybersectony/phishing-email-detection-distilbert_v2.4.1
- Modelo comparado ptouch: https://huggingface.co/ptouch/phishing-distilbert-cyber207
