# XeWay/Hy4.1-Flash-AutoRound-Native-INT3

## Resumen

Hy4.1-Flash-AutoRound-Native-INT3 es una cuantización mixta de precisión reducida del modelo Hy4.1-Flash de Tencent, empaquetada en el formato propietario XeWay Native (`xeway-native-plain-v1`) por el usuario XeWay. El paquete está diseñado para ejecutarse en GPUs Intel Arc (Alchemist y Battlemage) mediante el motor de inferencia local XeWay, que expone una API compatible con OpenAI y Anthropic. No es un modelo nuevo, sino un artefacto de despliegue: parte de `intel-ai/Hy4.1-flash-MXFP4-AutoRound` (cuantización AutoRound MXFP4/MXFP8 del modelo base `tencent/Hy4.1-flash`) y reduce el tamaño combinando capas en MXFP4 sin pérdida con capas en INT3 de 3,25 bits por peso.

La arquitectura subyacente consta de 42 bloques: uno denso inicial, 41 capas MoE con 512 expertos enrutados y 16 activos por token, 4 capas Engram y un borrador especulativo DFly2.1 de 5 capas. El paquete es text-only (`max_par: 1`) y ocupa 140,7 GB en disco (131,0 GiB), con un perfil residente en VRAM de aproximadamente 71,3 GB. El autor ha medido el funcionamiento en 3× Intel Arc Pro B70 de 32 GB, con 25,6 tok/s de decodificación agregada y una tasa de aceptación del borrador especulativo del 22,5 %.

Su relevancia es acotada pero específica: ofrece una vía para ejecutar un modelo MoE de gran tamaño en hardware Intel Arc, un ecosistema con mucha menos oferta de inferencia optimizada que NVIDIA, a costa de depender de un formato y un motor propietarios y de una licencia restrictiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE: 42 bloques (1 denso + 41 MoE), 512 expertos enrutados, 16 activos por token; 4 capas Engram; borrador especulativo DFly2.1 de 5 capas |
| Parámetros totales | No disponible (el repo ocupa 335,8 GB; el paquete INT3 ocupa 140,7 GB) |
| Parámetros activos | 16 de 512 expertos por token (el número absoluto de parámetros activos no está disponible) |
| Longitud de contexto | Hasta 32.768 tokens en la configuración medida (`--max-context 32768`); el máximo nativo del modelo base no está disponible |
| Tipos de cuantización | Mixta: 21 roles en MXFP4 sin pérdida (4,25 bpw) + 102 roles en AutoRound3 INT3 (3,25 bpw, grupo de 128); proyecciones densas, embedding, LM head y tabla Engram en Q8_0; normas, routers, indexadores y hyper-connections en F32 |
| Idiomas soportados | No disponible (el paquete no declara idiomas; el tokenizador `hy_v4` tiene 120.832 tokens de vocabulario) |
| Licencia | Tencent Hy License 1.0 (`other`), heredada del modelo base |
| Formato de pesos | XeWay Native (`xeway-native-plain-v1`), sin GGUF; ficheros `tensors.bin`, `experts.bin`, `dfly/tensors.bin` y `xeway_model.json` con tamaños y SHA-256 por fichero |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4.1-flash` es un transformer MoE con 42 bloques: un bloque denso de entrada seguido de 41 capas MoE con 512 expertos enrutados de los que se activan 16 por token. Además incorpora 4 capas Engram (una tabla de embedding por capa de 660.006.416 × 96 entradas, transmitida bajo demanda en Q8_0 y no residente en VRAM) y un borrador especulativo propio DFly2.1 de 5 capas que predice tokens contra las capas objetivo 25, 29, 33, 37 y 41. El tokenizador es BPE nativo `hy_v4` con 120.832 tokens de vocabulario y 119.744 fusiones.

La innovación del paquete está en la estrategia de cuantización, no en el entrenamiento. Se preservan en MXFP4 sin pérdida los 4 bloques MoE frontera (`blk.1, 2, 40, 41`) y las proyecciones `down_proj` de las 9 capas MoE interiores con atención dispersa u objetivo DFly (`blk.5, 9, 13, 17, 21, 25, 29, 33, 37`), en total 21 roles y 13,48 GB. Los 102 roles de expertos restantes (50,05 GB) se cuantizan con AutoRound3, que combina recorte MSE-óptimo y ajuste afín por mínimos cuadrados en grupos de 128 valores a 3,25 bpw. Las proyecciones densas, el embedding de tokens y la LM head se empaquetan en Q8_0. No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto en modalidad solo texto (`max_par: 1`); el autor indica que la visión nativa no se ha medido.
- Razonamiento y matemáticas básicas: en las pruebas del autor, una pregunta corta de matemáticas devuelve `391` de forma determinista en dos ejecuciones.
- Tool calling y function calling: superado 40/40 en el script `qual.py tools` con 40 llamadas.
- Contexto largo: recuperación de agujas a 8.000 tokens (7.925 tokens en 15,976 s) y a 28.000 tokens (27.525 tokens en 54,737 s).
- Decodificación especulativa mediante el borrador DFly2.1 incluido en el paquete, con `--spec 8 --max-t 8 --draft mtp`.
- Servidor con API compatible con OpenAI (SSE streaming) y Anthropic (`/v1/messages`).
- Plantilla de chat y mapeo de tokens especiales `:opensource` incluidos en el tokenizador.
- Reparto por capas entre varias GPUs (`--layer-split`, `--split-device`) y expertos mapeados en memoria (`--mmap-experts`).

## Casos de uso

- Inferencia local en estaciones con GPUs Intel Arc: el paquete está pensado para ejecutarse en una o varias Arc Alchemist o Battlemage; en la configuración medida (3× Arc Pro B70 de 32 GB) el servidor queda listo en 92,02 s con el 100 % de los pesos residentes en VRAM.
- Asistentes de chat con contexto largo: con 32.768 tokens de ventana y recuperación verificada a 28.000 tokens, es adecuado para análisis de documentos extensos y conversaciones multi-turno sobre repositorios o informes.
- Automatización con herramientas: las 40 llamadas a funciones superadas en las pruebas permiten integrarlo como backend de agentes que invocan APIs mediante function calling.
- Sustitución de endpoints OpenAI o Anthropic en desarrollo: el servidor expone rutas compatibles con ambos formatos, lo que permite apuntar clientes existentes al motor local sin reescribir la capa de integración.
- Evaluación de cuantizaciones MoE: con tres niveles publicados (MXFP4, INT3 e INT2) sobre el mismo modelo base, sirve para estudios comparativos de degradación por cuantización en arquitecturas de expertos.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con pesos en disco controlados por el operador, evita enviar prompts a servicios externos, siempre que se respete la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones operativas en 3× Intel Arc Pro B70 de 32 GB con 91,7 GiB de RAM y el motor `release/xeway-2.0.0`:

| Comprobación | Resultado |
|---|---|
| Arranque del servidor | 92,02 s |
| VRAM ocupada (`xe0` / `xe1` / `xe2`) | 19,4 / 21,4 / 31,1 GiB sobre 31,9 GiB por tarjeta |
| Pruebas básicas, escalera de contexto y over-limit | 7/7 PASS (matemáticas `391`, SSE, Anthropic `/v1/messages`, agujas a 8.000 y 28.000 tokens, HTTP 400 al exceder el límite) |
| Llamadas a herramientas (`qual.py tools`) | 40/40 PASS |
| Calidad determinista codiciosa (`q0..q8`) | 9/9 PASS en 402,1 s |
| Decodificación (`c=1`, 4 prompts × 512 tokens, temp 0) | 25,6 tok/s mediana agregada; 29,2 tok/s por chat |
| Aceptación del borrador DFly2.1 | 22,5 % (2.492 de 11.051 borradores aceptados) |

Quedan sin medir: una tarjeta, dos tarjetas, configuraciones de 4/6/8 tarjetas, Arc Alchemist, formas con menos VRAM, visión nativa y la sonda completa de calidad con 24 preguntas muestreadas y codiciosas.

## Requisitos de hardware

- VRAM residente estimada: unos 71,3 GB (66,4 GiB) para pesos densos y expertos, más la tabla Engram de 67,3 GB transmitida bajo demanda desde disco.
- Configuración medida: 3× Intel Arc Pro B70 de 32 GB con 91,7 GiB de RAM y almacenamiento local SATA SSD/NVMe; con reparto `--layer-split 12,25 --split-device 1,2`.
- GPU compatibles declaradas: Intel Arc Alchemist y Battlemage; configuraciones de 1, 2, 4, 6 u 8 tarjetas no están medidas.
- No cabe en GPUs de consumo convencionales de 24 GB como la RTX 4090 en una sola tarjeta, dado el perfil residente de 71,3 GB; el empaquetado está orientado a Intel Arc.
- Despliegue: motor XeWay (`xeway get hy41flash-autoround-native INT3` y `xeway start xeway-hy41flash-autoround-native-int3`); el formato propietario no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento conocidos: arranque de 92 s y 25,6 tok/s de decodificación agregada en la configuración de tres tarjetas.

## Comparativa con modelos similares

| Modelo | Tamaño en disco | Perfil residente | Cuantización de expertos | Formato | Licencia |
|---|---|---|---|---|---|
| XeWay Hy4.1-Flash Native MXFP4 | 156,1 GB (145,3 GiB) | 86,7 GB (80,7 GiB) | MXFP4 sin pérdida, 41 capas, 4,25 bpw | XeWay Native | Tencent Hy License 1.0 |
| XeWay Hy4.1-Flash Native INT3 (este) | 140,7 GB (131,0 GiB) | 71,3 GB (66,4 GiB) | 21 roles MXFP4 + 102 roles AutoRound3, 3,25 bpw | XeWay Native | Tencent Hy License 1.0 |
| XeWay Hy4.1-Flash Native INT2 | 122,1 GB (113,7 GiB) | 52,7 GB (49,1 GiB) | 21 roles AutoRound3 + 102 roles AutoRound2, 2,25 bpw | XeWay Native | Tencent Hy License 1.0 |
| `intel-ai/Hy4.1-flash-MXFP4-AutoRound` | No disponible | No disponible | AutoRound MXFP4/MXFP8 | No disponible | Tencent Hy License 1.0 |
| `tencent/Hy4.1-flash` (base) | No disponible | No disponible | Peso completo o el publicado por el autor | No disponible | Tencent Hy License 1.0 |

No se han localizado alternativas de otros ecosistemas directamente comparables para hardware Intel Arc en la información proporcionada.

## Limitaciones y advertencias

- Licencia Tencent Hy License 1.0: no es una licencia permisiva; conviene revisar las condiciones de uso comercial antes de desplegarlo.
- Formato y motor propietarios: el paquete solo funciona con XeWay, lo que limita la portabilidad y el soporte de la comunidad.
- Cuantización agresiva: 102 roles de expertos a 3,25 bpw implican degradación de calidad no cuantificada con benchmarks; el autor solo publica pruebas deterministas internas.
- Cobertura de pruebas parcial: no hay mediciones en una o dos tarjetas, en Arc Alchemist, ni del modo de visión; el rendimiento en una sola GPU es desconocido.
- Bug conocido del motor: `json_schema` falla en la configuración medida por un defecto preexistente de `plain_generate.cpp` (EOS por defecto vacío en paquetes nativos), no del paquete.
- Tamaño total del repositorio: 335,8 GB, que incluyen ficheros de distintos niveles de cuantización; el requisito real de disco del nivel INT3 es de 140,7 GB más espacio temporal.
- Idiomas no declarados en el paquete: el soporte multilingüe no está verificado ni documentado en la información disponible.
- Riesgo de alucinación no evaluado con conjuntos de referencia; las únicas pruebas de fidelidad son la recuperación de agujas en contexto largo.
- Tabla Engram de 67,3 GB transmitida bajo demanda: el rendimiento depende del subsistema de almacenamiento y de la caché disponible.

## Enlaces

- Hugging Face: https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-INT3
- Variante de referencia MXFP4: https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-MXFP4
- Variante INT2: https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-INT2
- Modelo intermedio cuantizado por Intel: https://huggingface.co/intel-ai/Hy4.1-flash-MXFP4-AutoRound
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Motor XeWay: https://github.com/WelcomeToTheWeb/XeWay
