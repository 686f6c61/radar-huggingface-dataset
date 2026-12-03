# RightWayAI/Polaris-Mist

## Resumen

Polaris-Mist es un modelo de token-classification especializado en redaccion semantica de informacion sensible, desarrollado por RightWay AI Research. A diferencia de los pipelines hibridos basados en expresiones regulares o los taggers ligeros, este modelo detecta 12 categorias criticas para empresas (D12) en un unico pase forward seguido de decodificacion Viterbi, sin regexes, listas negras ni filtros heurísticos en tiempo de inferencia. Esta disenado para cubrir no solo PII convencional (nombre, telefono, email, direccion, identificadores) sino tambien secretos comerciales contextuales y cuasi-identificadores.

La arquitectura es no autorregresiva: combina una pre-tokenizacion aislada por puntuacion, contextualizacion bidireccional y un CRF de cadena lineal exacto con 49 etiquetas BIOES. El repositorio ocupa 4.2 GB y el modelo opera en 4.51 GiB de VRAM en BF16, con latencias declaradas de 9 a 15 ms por documento con batch de 8. Soporta seis idiomas (ingles, chino, aleman, frances, espanol y japones) y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en el tratamiento de secretos empresariales como los acuerdos de nivel de servicio, los suelos de precios o las clausulas de fusiones y adquisiciones, que los sistemas de PII clasicos no cubren. Ademas, el autor declara cero falsos positivos sobre identificadores tecnicos benignos (SHAs de git, digests Docker, hashes de compilador), un problema recurrente en entornos de CI/CD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional no autorregresivo con CRF de cadena lineal (49 etiquetas BIOES) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor reporta ejecucion en BF16) |
| Idiomas soportados | en, zh, de, fr, es, ja, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

Polaris-Mist es un modelo de prediccion estructurada no autorregresivo. El pipeline consta de tres etapas: una pre-tokenizacion aislada por puntuacion (denotada como R_iso en la model card), una fase de contextualizacion bidireccional sobre las representaciones resultantes y una capa CRF de cadena lineal exacta con 49 etiquetas en formato BIOES que resuelve la secuencia mediante Viterbi. Esta combinacion permite etiquetar spans de forma coherente sin generacion autoregresiva, lo que explica las latencias bajas declaradas (9-15 ms por documento con batch de 8).

El modelo cubre 12 categorias sensibles (D12): name, phone, email, address, id, order, account, credential, organization, contract, trade_secret y quasi_identifier. Las dos ultimas son las mas diferenciales: trade_secret captura clausulas dependientes de contexto como suelos de precios o limites de fusiones, y quasi_identifier detecta spans que permiten reidentificacion. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; se trata de un modelo discriminativo, por lo que el ajuste por preferencias no seria el mecanismo habitual.

## Capacidades

- Deteccion y redaccion de PII convencional: nombre, telefono, email, direccion, identificadores, numeros de pedido y de cuenta, credenciales y organizaciones.
- Deteccion de secretos comerciales contextuales (trade_secret): suelos de precios, limites de fusiones y adquisiciones, formulas propietarias.
- Deteccion de cuasi-identificadores (quasi_identifier) que permiten reidentificacion.
- Redaccion reversible: el pipeline devuelve texto redactado con marcadores del tipo [CONTRACT_e0] que permiten reconstruir el original.
- Discriminacion de identificadores tecnicos benignos: distingue claves API reales de SHAs de git, digests Docker sha256, hashes de compilador, SKUs y payloads de inyeccion de prompt (0/29 falsos positivos negativos declarados).
- Multilingue en seis idiomas (en, zh, de, fr, es, ja) y evaluacion multilingue en piimb.
- Prediccion estructurada en un unico pase forward con decodificacion Viterbi.
- No se declara soporte de tool calling, agentes ni modos de razonamiento; es un modelo de etiquetado, no generativo.

## Casos de uso

- Redaccion de documentos legales antes de compartirlos con terceros: el modelo identifica clausulas de contratos (contract), organizaciones y secretos comerciales (trade_secret) en un solo pase, lo que permite anonimizar borradores de MSA o acuerdos de fusiones sin exponer suelos de precios ni limites economicos.
- Cumplimiento de privacidad en pipelines de datos: integrado como etapa previa al almacenamiento o al envio a un LLM de terceros, redacta PII de forma reversible, de modo que el texto original puede recuperarse desde el vault si es necesario.
- Saneamiento de logs y trazas de aplicaciones: al no disparar falsos positivos sobre SHAs de git ni digests Docker, puede aplicarse sobre logs de CI/CD sin enmascarar identificadores de build legitimos.
- Preparacion de datasets para entrenamiento: elimina PII y cuasi-identificadores de corpus multilingues (en, zh, de, fr, es, ja) antes de publicarlos o usarlos en ajuste fino.
- Atencion al cliente y soporte: redacta conversaciones multi-turno que contienen emails, telefonos y numeros de pedido antes de enviarlas a sistemas de analitica o de QA.
- Deteccion de fugas de credenciales en repositorios y correos: distingue claves API reales de hashes benignos, lo que reduce el ruido en alertas de seguridad.
- Gateways de seguridad on-premise: el autor ofrece una edicion Pro con gateway Rust HTTP/gRPC y vault de tokens con estado para despliegues en air-gapped; la version abierta puede integrarse como microservicio de redaccion en arquitecturas internas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente; metrica Span F1 con IoU >= 0.50):

| Sistema | VRAM BF16 | Nemotron-PII test (F1 / latencia) | Gretel EN test (F1 / latencia) | piimb Multilang test (F1 / latencia) | Suite D comun (F1 / negFP) | Suite E OOD (F1 / negFP) |
|---|---|---|---|---|---|---|
| Microsoft Presidio | CPU | 0.6417 / 22.2 ms | 0.4806 / 12.6 ms | 0.4153 / 14.4 ms | 0.5231 / 11/19 | 0.3475 / 8/9 |
| Piiranha-v1 (280M) | 1.1 GiB | 0.7073 / 21.3 ms | 0.4880 / 17.4 ms | 0.8151 / 18.7 ms | 0.3961 / 10/19 | 0.4095 / 3/9 |
| GLiNER-multi-PII-v1 | 1.8 GiB | 0.7172 / 21.8 ms | 0.6601 / 18.5 ms | 0.7511 / 19.5 ms | 0.7878 / 16/19 | 0.7157 / 5/9 |
| Polaris-Mist (este repo) | 4.51 GiB | 0.9208 / 14.7 ms | 0.8985 / 13.6 ms | 0.8780 / 9.4 ms | 1.0000 / 0/19 | 0.9942 / 0/9 |
| Polaris-Mist Pro (empresa) | 15.16 GiB | 0.9251 / 42.5 ms | 0.9066 / 59.3 ms | 0.8995 / 26.9 ms | 0.9990 / 0/19 | 0.9934 / 0/9 |

Ademas, el autor declara para la edicion Pro un 81.2 % de Strict EM y un 99.56 % de Character Recall en Suite E. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible, lo que es coherente con la naturaleza discriminativa del modelo.

## Requisitos de hardware

- VRAM estimada: 4.51 GiB en BF16 para la version abierta; la edicion Pro requiere 15.16 GiB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GiB de VRAM para la version abierta; A100 o H100 para despliegues de alto throughput con la edicion Pro.
- Cabe en GPU de consumo: si, en tarjetas con 8 GiB o mas (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores). En 6 GiB puede requerir cuantizacion, aunque el autor no documenta formatos de cuantizacion.
- Opciones de despliegue: el SDK oficial se instala via pip desde el repositorio de GitHub (polaris_mist.PolarisMistPipeline). No se documenta soporte explicito para vLLM, llama.cpp, Ollama o TGI; al ser un modelo de token-classification con CRF, el despliegue tipico seria un servidor de inferencia PyTorch propio. La edicion Pro ofrece gateway Rust HTTP/gRPC.
- Latencia y throughput: 9-15 ms por documento con batch de 8 segun el autor; 14.7 ms en Nemotron-PII, 13.6 ms en Gretel EN y 9.4 ms en piimb multilingue.

## Comparativa con modelos similares

| Modelo | Parametros | VRAM BF16 | F1 Nemotron-PII | F1 Gretel EN | F1 piimb | Licencia |
|---|---|---|---|---|---|---|
| Polaris-Mist | no disponible | 4.51 GiB | 0.9208 | 0.8985 | 0.8780 | Apache 2.0 |
| Piiranha-v1 | 280M | 1.1 GiB | 0.7073 | 0.4880 | 0.8151 | no disponible en la informacion |
| GLiNER-multi-PII-v1 | no disponible | 1.8 GiB | 0.7172 | 0.6601 | 0.7511 | no disponible en la informacion |
| Microsoft Presidio | basado en reglas | CPU | 0.6417 | 0.4806 | 0.4153 | no disponible en la informacion |

Polaris-Mist supera a las alternativas en las tres suites declaradas, a costa de un mayor consumo de VRAM (4.51 GiB frente a 1.1-1.8 GiB de los taggers ligeros) y de no cubrir el caso de uso basado en CPU de Presidio. La edicion Pro, con 15.16 GiB, ofrece mejoras marginales en F1 y cobertura empresarial adicional (vault de tokens, gateway Rust).

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y no han sido verificados de forma independiente (verified: false en el model-index).
- No se documentan sesgos conocidos ni auditorias de equidad; al operar sobre PII, un sesgo en la deteccion de nombres podria infrarrepresentar ciertos grupos demograficos.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos negativos en spans ambiguos o de falsos positivos en dominios muy alejados del entrenamiento (OOD).
- La longitud de contexto no esta disponible, lo que dificulta planificar documentos largos; se desconoce el comportamiento en truncamientos.
- El soporte de espanol esta declarado, pero no se ofrecen metricas especificas por idioma mas alla de la suite multilingue piimb.
- La licencia Apache 2.0 permite uso comercial, pero las capacidades avanzadas de produccion (vault reversible con estado, gateway Rust, air-gapped) se reservan a la edicion Pro de pago.
- El modelo no es generativo: no admite tool calling, agentes ni razonamiento multi-paso; cualquier expectativa en ese sentido es incorrecta.
- El SDK se distribuye via instalacion desde GitHub (pip install git+...), no como paquete en PyPI, lo que anade dependencia del repositorio y de su mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/RightWayAI/Polaris-Mist
- Paper (arXiv): https://arxiv.org/abs/2612.00074
- Demo interactiva en HF Spaces: https://huggingface.co/spaces/RightWayAI/Polaris-Mist-Demo
- Repositorio GitHub: https://github.com/RightWayAI-Inc/Polaris-Mist
- API Playground: https://getpolaris.us/mist/api/
- Sitio web del autor: https://rightway.ai
