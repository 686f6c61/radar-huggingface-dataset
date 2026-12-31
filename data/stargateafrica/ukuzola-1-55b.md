# StargateAfrica/Ukuzola-1.55B

## Resumen

Ukuzola-1.55B es un modelo de reconocimiento automático del habla (ASR) desarrollado por Stargate Africa NPC, especializado en las lenguas nguni del sur de Africa: zulu (isiZulu), xhosa (isiXhosa), ndebele (isiNdebele) y suazi (Siswati). Se trata de un ajuste fino (fine-tune) de `openai/whisper-large-v3` de aproximadamente 1.550 millones de parametros, con un enfasis explicito en acentos, patrones de habla y usos linguisticos de Sudafrica.

El modelo aborda un problema de baja cobertura: las lenguas nguni estan infrarrepresentadas en los sistemas ASR comerciales, hasta el punto de que el modelo base Whisper Large v3 produce tasas de error por palabra (WER) superiores al 100% en estas lenguas segun las evaluaciones publicadas en la propia model card. Ukuzola-1.55B reduce ese WER a cifras de un solo digito en varios idiomas del benchmark Mzansi Voice 100.

Es relevante ahora por su caracter de modelo fundacional de acceso restringido para investigacion academica en tecnologias del habla inclusivas en Sudafrica. Su distribucion se realiza unicamente en formato GGML (F16) para whisper.cpp, con licencia de investigacion no comercial y acceso bajo solicitud (gated).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (heredada de Whisper Large v3) |
| Parametros totales | ~1,55 mil millones (denominacion del modelo; sin desglose detallado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 (unico artefacto publicado: `ggml-Ukuzola-1.55B.bin`, F16, SHA-256 `aa27549be8e753632891aaafdf961a92299f1dddf9af2b54a5cbb0df22307c5e`) |
| Idiomas soportados | Zulu (zu), xhosa (xh), ndebele (nr), suazi (ss) |
| Licencia | Stargate Africa Research and Academic Licence (`stargate-africa-research-academic-licence`, licencia "other", acceso gated) |
| Formato de pesos | GGML (F16); sin safetensors publicados |

## Arquitectura y entrenamiento

El modelo se construye mediante ajuste fino sobre `openai/whisper-large-v3`, un transformer encoder-decoder disenado originalmente para transcripcion y traduccion de voz a texto. La model card indica "OpenAI Whisper Large" como modelo base, mientras que los metadatos de Hugging Face lo identifican explicitamente como `openai/whisper-large-v3`. La arquitectura resultante, por tanto, hereda el encoder de audio y el decoder autorregresivo de Whisper, y el artefacto distribuido es compatible con `whisper.cpp` sin modificaciones.

No se detalla en la informacion disponible el numero de tokens de audio ni las horas de datos utilizadas en el ajuste fino, la composicion del dataset (origenes, hablantes, dominio, ruido), ni si se aplicaron tecnicas de alineacion, reinforcement learning o filtrado de calidad. Tampoco se documenta la tecnica de entrenamiento (learning rate, congelacion de capas, etc.). La unica innovacion operativa destacable documentada es el enrutamiento de lenguaje por compatibilidad inversa: el artefacto ocupa slots de idioma existentes en Whisper y la model card recomienda llamar con `language="auto"`, ignorando el alias de idioma que aparezca en los logs.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en zulu, xhosa, ndebele y suazi, con foco en acentos y habla de Sudafrica.
- Ejecucion en runtime estandar de whisper.cpp y wrappers que soporten la opcion estandar de idioma.
- Seleccion automatica de idioma mediante `language="auto"`.
- No se documenta soporte de tool calling, function calling, modo agente, razonamiento multi-paso, vision, audio-to-audio ni traduccion.
- No se documenta capacidad multilingue fuera de las cuatro lenguas nguni del modelo.

## Casos de uso

- **Evaluacion academica de ASR para lenguas nguni**: investigadores pueden usar el modelo como linea base o sistema de comparacion sobre corpus de zulu, xhosa, ndebele y suazi, gracias a que es un fine-tune sobre Whisper Large v3 y al benchmark publicado Mzansi Voice 100.
- **Construccion de corpus y documentacion linguistica**: transcripcion de grabaciones de campo en comunidades hablantes de lenguas nguni para crear transcripciones iniciales que luego revise un hablante nativo; el WER de 3,17% en xhosa sobre Mzansi Voice 100 lo hace util como primer paso de anotacion.
- **Prototipos educativos de tecnologia del habla**: docentes y estudiantes pueden desplegar subtitulado o transcripcion de clases o entrevistas en whisper.cpp en hardware modesto, dado que el artefacto es de 6,2 GB en F16 y compatible con el binario estandar.
- **Investigacion sociolinguistica**: anotacion automatica de entrevistas orales para analisis de uso linguistico en Sudafrica, con el modelo configurado en `language="auto"` para que gestione la alternancia entre las cuatro lenguas del conjunto.
- **Validacion de sistemas comerciales en fase de I+D no comercial**: un equipo puede medir la brecha entre su ASR propietario y un sistema especifico para nguni usando los datasets `mzansi_voice_100` y `mzansi_lekker_voice_100` como referencia.
- **Accesibilidad en entornos de investigacion no comercial**: generacion de subtitulos para contenidos audiovisuales en lenguas nguni en proyectos de universidades o ONG, donde la licencia de investigacion y uso academico es suficiente.

## Benchmarks y rendimiento

Los resultados publicados comparan el artefacto `ggml-Ukuzola-1.55B.bin` (Test) frente al control `openai/whisper-large-v3` (Control). Cada benchmark contiene 100 enunciados por idioma (400 en total). Menor WER es mejor; "pp" indica puntos porcentuales.

**Mzansi Voice 100** (`StargateAfrica/mzansi_voice_100`) — WER agregado de Ukuzola: 10,754%.

| Idioma | Enunciados | WER control | WER test | Delta test-control |
|---|---:|---:|---:|---:|
| nr | 100 | 119,700% | 6,483% | -113,217 pp |
| ss | 100 | 240,500% | 9,319% | -231,181 pp |
| xh | 100 | 149,600% | 3,172% | -146,428 pp |
| zu | 100 | 118,500% | 16,465% | -102,035 pp |

**Mzansi Lekker Voice 100** (`StargateAfrica/mzansi_lekker_voice_100`) — WER agregado de Ukuzola: 24,397%.

| Idioma | Enunciados | WER control | WER test | Delta test-control |
|---|---:|---:|---:|---:|
| nr | 100 | 119,700% | 6,483% | -113,217 pp |
| ss | 100 | 240,500% | 9,319% | -231,181 pp |
| xh | 100 | 153,100% | 40,937% | -112,163 pp |
| zu | 100 | 123,400% | 21,359% | -102,041 pp |

**Advertencia**: las cifras de control superiores al 100% indican que Whisper Large v3 no transcribe de forma util estos idiomas sin ajuste; la mejora es sobre un punto de partida muy debil, no sobre un ASR multilingue maduro. No hay otros benchmarks publicados (por ejemplo, evaluaciones independientes o comparacion con modelos de Speechmatics, Meta MMS o similares).

## Requisitos de hardware

- **VRAM estimada para inferencia**: el artefacto F16 pesa 6,2 GB, por lo que se requieren al menos unos 7-8 GB de memoria disponible para cargarlo sin cuantizar; whisper.cpp puede operar parcialmente en CPU.
- **GPU recomendadas**: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 8 GB, RTX 3070, RTX 4060, RTX 4070, RTX 4090, A100, H100). No hay cifras de throughput publicadas para el modelo ajustado.
- **Consumer GPU**: cabe en GPUs de gama media con 8-12 GB de VRAM en F16; en caso de cuantizacion a int4/int8 no esta documentado por el autor (solo se publica F16).
- **Opciones de despliegue**: `whisper.cpp` sin modificaciones (formato GGML nativo) y wrappers que soporten la opcion estandar de idioma de Whisper. No se documenta soporte de vLLM, TGI ni Ollama (no aplicable a ASR). La model card recomienda llamar con `language="auto"`.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ukuzola-1.55B | ~1,55 B (Whisper Large v3) | No disponible | zu, xh, nr, ss | Stargate Africa Research and Academic (no comercial sin permiso) | Gated, GGML F16 |
| openai/whisper-large-v3 (control) | ~1,55 B | No disponible en los datos | Multilingue general | MIT / Apache segun version | Publico, safetensors y GGML |
| Otros fine-tunes de Whisper para lenguas africanas explicitamente documentados en la informacion | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay en la informacion proporcionada benchmarks de otros modelos dedicados a lenguas nguni, por lo que no se puede hacer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- **Licencia no comercial**: la licencia Stargate Africa Research and Academic prohibe uso comercial (productos, servicios de pago, ventaja comercial) sin autorizacion escrita previa de Stargate Africa NPC. El contacto indicado es `contact@stargateafrica.org`.
- **Acceso gated**: el modelo exige aceptar terminos, aportar organizacion, uso previsto y confirmar el uso solo de investigacion.
- **Rendimiento desigual por idioma**: en Mzansi Lekker Voice 100, xhosa tiene WER de 40,937% y zulu 21,359%, frente a 3,172% en xhosa en Mzansi Voice 100. El dominio de audio y vocalisationes afecta mucho al rendimiento.
- **Solo F16 publicada**: no hay variantes cuantizadas oficiales, lo que limita el despliegue en dispositivos con menos de ~7-8 GB.
- **Riesgo de alucinacion**: inherente a Whisper; con los WER altos en condiciones dificiles (Lekker Voice), el decoder puede producir transcripciones inventadas en segmentos con ruido o silence. No se documenta mecanismo de mitigacion.
- **Enrutamiento de idioma no estandar**: la model card aclara que el modelo usa slots de idioma existentes de Whisper para compatibilidad inversa y que el alias reportado en logs debe ignorarse; usar `language="auto"`. Integrar esto en pipelines productivos requiere cuidado.
- **Sin datos de generalizacion**: los benchmarks son del propio autor sobre datasets del propio autor, con 400 enunciados totales; no hay evaluacion externa.
- **Sin documentacion de sesgos**: no se publica analisis de sesgos por genero, edad, region o acento, pese a que el modelo se presenta como dirigido a acentos especificos de Sudafrica.
- **Actor unico**: un solo modelo de una sola organizacion (Stargate Africa NPC); se recomienda validacion con datos propios antes de cualquier uso, incluso academico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StargateAfrica/Ukuzola-1.55B
- Terminos de licencia y condiciones: https://stargateafrica.org/model-terms
- Dataset de evaluacion Mzansi Voice 100: https://huggingface.co/datasets/StargateAfrica/mzansi_voice_100
- Dataset de evaluacion Mzansi Lekker Voice 100: https://huggingface.co/datasets/StargateAfrica/mzansi_lekker_voice_100
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Contacto de acceso comercial: contact@stargateafrica.org
- Runtime compatible: whisper.cpp (no se enlaza URL especifica en la informacion disponible)
