# SonoJot/sonojot-desktop-addons-v2

## Resumen

SonoJot Desktop Addons v2 (`sonojot-desktop-addons-v2`) es un paquete de complementos modulares publicado por SonoJot para su modelo base de reconocimiento automático del habla `sonojot-desktop-en-v1` (identificador interno `G470-P9`), de gama CPU. No es un modelo de lenguaje ni un ASR completo por sí mismo: es un conjunto de artefactos (una cabeza CTC cuantizada, cinco modelos de lenguaje KenLM de 5-gramas, un puntero ONNX de formato y un recetario de rescoring acústico en C) que añaden soporte multilingüe europeo y mejoras de precisión sin modificar un solo byte del modelo base.

El paquete resuelve un problema concreto: el modelo base `sonojot-desktop-en-v1` está bloqueado en inglés y no puede reentrenarse. La solución es un injerto de 3,24 MB con las 5.888 filas no inglesas de la cabeza CTC Granite (`desktop_eu_non_en_ctc_head_q4g128.safetensors`), que desbloquea ES, DE, FR, IT y PT sin duplicar el codificador de 259 MB, acompañado de cinco KenLM de 5-gramas Kneser-Ney (4,37-5,33 MB cada uno) para rescoring.

Su relevancia radica en el enfoque de ingeniería: despliegue en CPU con un WER macro FLEURS EU5 de 6,769%, cercano al 6,475% de un modelo stock BF16 de 940 MB, usando una fracción del espacio. El repositorio ocupa 0,0 GB según Hugging Face, lo que sugiere que los artefactos pesados se referencian externamente o no están subidos al repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: CTC head Granite (base) + rescoring TDT (Parakeet v2) + KenLM 5-gram Kneser-Ney + FormatHead ONNX |
| Parametros totales | No disponible (no se publican recuentos de parámetros; el repo pesa 0,0 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | Q4 g128 (cabeza CTC, `q4g128.safetensors`); int8 (FormatHead ONNX); 4-bit (forward TDT de Parakeet v2) |
| Idiomas soportados | en, es, de, fr, it, pt |
| Licencia | Apache 2.0 (con aviso adicional en `LICENSE_NOTICE.txt` para textos Europarl sin licencia explícita) |
| Formato de pesos | safetensors (cabeza CTC), ONNX (FormatHead), C (rescoring), JSON (puntero y manifiesto) |

## Arquitectura y entrenamiento

El paquete se compone de tres bloques. El primero, `desktop_eu/`, injerta las 5.888 filas no inglesas de la cabeza CTC Granite sobre el codificador congelado de `sonojot-desktop-en-v1` (`G470-P9`) en cuantización Q4 g128, con un tamaño de injerto de 3,24 MB y un total de 27,73 MB incluyendo los cinco KenLM. Los KenLM son modelos de 5-gramas Kneser-Ney de entre 4,37 y 5,33 MB cada uno, entrenados con textos de procedimientos del Parlamento Europeo (Europarl, sin licencia explícita, ver `LICENSE_NOTICE.txt`), CommonVoice-17 (CC0) y MLS (CC-BY-4.0). Solo se distribuyen estadísticas de n-gramas; se filtraron fugas de Wikipedia y se aplicó un filtro estricto de fuga de 8-gramas sobre FLEURS.

El segundo bloque, `fh_v1_pointer.json`, es un puntero de cero duplicación al `FormatHead v1` bloqueado en `vault/phase10_format_head/format_head_desktop_int8.onnx` (6,25 MB), con perfil residual Modo B (`p_override_punct=0.95`, `p_override_case=0.98`) y hashes SHA-256 verificados. El tercero, `desktop_pro_v2/`, es una receta de rescoring acústico puro en CPU: `manifest.json` y `tdt_banded_rescorer.c`, que combina el haz beam-16 top-6 de `G470-P9` con el scoring forward TDT 4-bit de `sonojot-parakeet-v2` (`w_ac=1.0`, `w_tdt=0.75`).

No se documenta número de tokens de entrenamiento, composición completa del dataset ni si hubo RLHF o DPO (no aplica a un ASR). La innovación destacable es el injerto de cabeza CTC sin duplicar el codificador, y el rescoring bandeado TDT en C puro para CPU.

## Capacidades

- Reconocimiento automático del habla multilingüe en seis idiomas: inglés, español, alemán, francés, italiano y portugués.
- Desbloqueo de los cinco idiomas europeos no ingleses en el modelo base bloqueado en inglés, mediante la cabeza CTC injertada.
- Rescoring con modelos de lenguaje KenLM de 5-gramas Kneser-Ney por idioma.
- Puntuación y capitalización mediante FormatHead v1 (perfil residual Modo B con probabilidades de override de puntuación y mayúsculas).
- Rescoring acústico combinado CTC + TDT (Parakeet v2 4-bit) para mejorar la precisión en CPU.
- Ejecución íntegra en CPU, sin requisitos de GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada distinto de voz ni modo thinking (es un paquete ASR, no un LLM).

## Casos de uso

- Transcripción de reuniones y actas en entornos corporativos europeos: el paquete añade ES, DE, FR, IT y PT al modelo base inglés, con un WER de 3,701% en el conjunto Meet y 21,504% en AMI-SDM, adecuado para actas internas con revisión humana.
- Subtitulado y transcripción de vídeo multilingüe en servidores sin GPU: el rescoring TDT en C puro y los KenLM de 5-gramas permiten ejecutar el pipeline completo en CPU con el codificador de 259 MB ya existente.
- Atención al cliente por voz en seis idiomas europeos: el injerto de 3,24 MB desbloquea los idiomas sin duplicar el modelo, lo que reduce el coste de despliegue en instalaciones on-premise.
- Dictado por voz en aplicaciones de escritorio: el conjunto Dict alcanza un 1,407% de WER, el más bajo de los verificados, lo que lo hace apto para dictado en productividad personal.
- Transcripción de reuniones parlamentarias o de organismos europeos: los KenLM se entrenaron con textos de Europarl, CommonVoice-17 y MLS, alineados con el dominio institucional europeo.
- Evaluación comparativa de ASR en CPU: el paquete sirve como referencia reproducible con métricas verificadas (Fast-5 5,170%, EDACC-500 14,388%, FLEURS-en 5,894%, VCB +SSD1 65,32%) para medir el impacto del rescoring y del injerto.
- Despliegue en dispositivos de borde sin conectividad: al no requerir GPU y pesar el injerto 3,24 MB, encaja en equipos con recursos limitados que ya ejecuten `sonojot-desktop-en-v1`.

## Benchmarks y rendimiento

| Conjunto | Metrica | Resultado |
|---|---|---|
| FLEURS EU5 (macro) | WER | 6,769% (paquete v2) |
| FLEURS EU5 (macro) | WER greedy | 6,934% |
| FLEURS EU5 (macro) | WER stock BF16 (940 MB) | 6,475% |
| Fast-5 | WER | 5,170% |
| AMI-SDM | WER | 21,504% |
| EDACC-500 | WER | 14,388% |
| FLEURS-en | WER | 5,894% |
| VCB +SSD1 | WER | 65,32% |
| Dict | WER | 1,407% |
| Meet | WER | 3,701% |

Los datos provienen de la model card del autor. No se publican comparativas con otros modelos ASR en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (ejecución en CPU; el codificador base ocupa 259 MB y el injerto 3,24 MB).
- GPU recomendadas: no aplica; el paquete está diseñado para el tier CPU `G470-P9`. No se documentan requisitos de GPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer si se usa el modelo base, pero el paquete está optimizado para CPU.
- Opciones de despliegue: ejecución nativa en CPU con el rescoring `tdt_banded_rescorer.c` compilado, el FormatHead v1 en ONNX Runtime y los KenLM cargados por el motor ASR del modelo base. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un ASR).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SonoJot Desktop Addons v2 | No disponible (injetro 3,24 MB + 27,73 MB KenLM; codificador base 259 MB) | No aplica (ASR) | FLEURS EU5 6,769%; Dict 1,407%; Meet 3,701% | Apache 2.0 | Hugging Face (repo 0,0 GB) |
| SonoJot Desktop EN v1 (`G470-P9`) | No disponible | No aplica (ASR) | Solo inglés; FLEURS-en 5,894% | No disponible | Modelo base bloqueado |
| SonoJot Parakeet v2 (4-bit TDT) | No disponible | No aplica (ASR) | Usado como scorer TDT en el rescoring | No disponible | Referenciado en la model card |
| Stock BF16 (940 MB) | No disponible | No aplica (ASR) | FLEURS EU5 6,475% | No disponible | Referencia de la model card |

No se dispone de comparativas con Whisper, Wav2Vec 2.0 u otros ASR en la información proporcionada.

## Limitaciones y advertencias

- El paquete no es autónomo: requiere el modelo base `sonojot-desktop-en-v1` (`G470-P9`) y el `vault/phase10_format_head/` referenciado por el puntero; sin ellos no funciona.
- Los KenLM se entrenaron con textos de Europarl sin licencia explícita, lo que puede afectar a la redistribución comercial; consultar `LICENSE_NOTICE.txt`.
- El WER en VCB +SSD1 es de 65,32%, muy alto; el paquete no es adecuado para ese dominio sin revisión.
- El WER en AMI-SDM es de 21,504%, también elevado para producción sin supervisión humana.
- El rendimiento reportado es del autor y no se ha verificado de forma independiente.
- El repositorio ocupa 0,0 GB, por lo que los artefactos pesados pueden no estar alojados en Hugging Face; verificar la disponibilidad real de los ficheros antes de integrarlo.
- El modelo base es de tier CPU y solo inglés; las mejoras multilingües dependen del injerto y de los KenLM, no de un reentrenamiento del codificador.
- No se documentan sesgos específicos, pero los datos de Europarl, CommonVoice y MLS introducen sesgos de dominio y de acento.
- Riesgo de alucinación en ASR: el rescoring con KenLM puede sobreajustar a n-gramas del dominio de entrenamiento y producir transcripciones plausibles pero incorrectas en dominios distintos.
- No soporta tool calling, agentes ni razonamiento multi-paso; no debe usarse como LLM.

## Enlaces

- Hugging Face: https://huggingface.co/SonoJot/sonojot-desktop-addons-v2
- Modelo base referenciado: `sonojot-desktop-en-v1` (`G470-P9`), sin enlace directo en la información proporcionada.
- Referencia interna del FormatHead: `vault/phase10_format_head/format_head_desktop_int8.onnx`, sin enlace público en la información proporcionada.
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
