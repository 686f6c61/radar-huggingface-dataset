# XformAI-india/IndicConformer-xrt

## Resumen

IndicConformer-xrt es un conjunto de paquetes de reconocimiento automatico del habla (ASR) derivados de los modelos IndicConformer de AI4Bharat, publicados por XformAI-india. Cada paquete contiene el codificador (encoder) y la salida CTC de un modelo `ai4bharat/indicconformer_stt_<lang>_hybrid_ctc_rnnt_large` por idioma, cuantizado a 8 bits por peso y distribuido en seis anchos de cuantizacion (16, 8, 6, 5, 4 y 3 bits).

El objetivo es llevar transcripcion de voz en 22 idiomas indicos a dispositivos con recursos limitados, incluidos telefonos moviles con GPU Mali-G77, donde los paquetes de 8 bits transcriben una grabacion de 4,3 s en 0,24-0,39 s en GPU frente a 0,6 s en CPU. La relevancia actual radica en que demuestra que cuantizaciones agresivas (hasta 3 bits) degradan poco la tasa de error de palabras en la mayoria de idiomas, habilitando ASR multilingue en el dispositivo sin depender de la nube.

El repositorio ocupa 14,8 GB y esta bajo licencia MIT. No se dispone de informacion sobre arquitectura interna detallada, numero de parametros ni datos de entrenamiento mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer hibrido CTC/RNNT (se distribuyen encoder y salida CTC) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de voz, no de texto) |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits por peso |
| Idiomas soportados | 22 idiomas indicos: as, bn, brx, doi, gu, hi, kn, kok, ks, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur |
| Licencia | MIT (pesos base bajo su licencia original) |
| Formato de pesos | XRT (paquetes propios del autor) |

## Arquitectura y entrenamiento

Los paquetes se construyen a partir de los modelos IndicConformer de AI4Bharat, un modelo por idioma con arquitectura Conformer hibrida CTC/RNNT en su variante large. XformAI-india extrae el codificador y la salida CTC de cada checkpoint y los empaqueta en formato XRT con cuantizacion de 8 bits por peso. Los paquetes de 16 y 8 bits se generan desde el checkpoint original, mientras que los de 6, 5, 4 y 3 bits se derivan de los valores de 16 bits (fecha 2026-12-05).

No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo etapas de ajuste con RLHF o DPO. La innovacion tecnica destacable es la evaluacion sistematica de la degradacion por cuantizacion en seis anchos, medida como palabras erroneas y como diferencias frente al paquete de 16 bits en 12 grabaciones del conjunto de desarrollo de FLEURS, tanto en portatil como en un telefono Dimensity 1200.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en 22 idiomas indicos.
- Transcripcion mediante salida CTC del codificador Conformer.
- Ejecucion en CPU (4 hilos) y en GPU movil (Mali-G77) con los paquetes de 8 bits.
- Seleccion automatica de idioma en la app: con varios reconocedores activos, cada uno escribe lo dicho y se conserva el mas seguro.
- Cuantizacion configurable de 16 a 3 bits para ajustar tamano y precision.
- No se documentan capacidades de traduccion, diarizacion, puntuacion ni marcas de tiempo.

## Casos de uso

- Transcripcion en el dispositivo en moviles de gama media: los paquetes de 8 bits (118 MB) se ejecutan en GPU Mali-G77 con 0,24-0,39 s para una grabacion de 4,3 s, adecuado para dictado y notas de voz sin conexion.
- Aplicaciones de accesibilidad para hablantes de idiomas indicos: la app integra los 22 idiomas como filas bajo Speech to Text y permite dictar sin elegir idioma previamente gracias a la seleccion por confianza.
- Atencion al cliente en centros de llamadas regionales: transcripcion de audio en hindi, bengali, tamil u odia con paquetes de 8 bits que mantienen la tasa de error del modelo de 16 bits (por ejemplo, 13% en hindi y 16% en bengali).
- Archivado y busqueda de grabaciones: transcripcion por lotes en servidor con los paquetes de 16 bits (232 MB por idioma) para indexar audio historico en 22 idiomas.
- Sistemas embebidos con memoria limitada: los paquetes de 3 bits (60 MB) permiten desplegar ASR en dispositivos con poca RAM, con degradacion moderada en idiomas como gujarati (19% de palabras erroneas frente a 19% en 16 bits) o urdu (18%).
- Investigacion en cuantizacion de ASR: la tabla comparativa por idioma y ancho de bits sirve como referencia para estudiar el impacto de la cuantizacion en modelos Conformer.
- Integracion en pipelines de voz para idiomas de bajos recursos como bodo (brx), konkani (kok), maithili (mai), manipuri (mni), sánscrito (sa) y santali (sat), donde los paquetes de 8 bits difieren del 16 bits en menos de 20 palabras de ~250-300.

## Benchmarks y rendimiento

La model card proporciona tasas de error de palabras (WER) sobre 12 grabaciones del conjunto de desarrollo de FLEURS y diferencias frente al paquete de 16 bits. Se muestran los idiomas con WER disponible en 16 bits:

| Idioma | 16 bits (232 MB) | 8 bits (118 MB) | 4 bits (74 MB) | 3 bits (60 MB) |
|---|---|---|---|---|
| as | 27% | 27% / 1 de 273 | 28% / 13 de 273 | 32% / 21 de 273 |
| bn | 16% | 16% / 1 de 197 | 18% / 9 de 197 | 21% / 17 de 197 |
| gu | 19% | 19% / 1 de 251 | 20% / 18 de 251 | 19% / 25 de 251 |
| hi | 13% | 13% / 1 de 295 | 12% / 10 de 295 | 14% / 21 de 295 |
| kn | 15% | 15% / 0 de 192 | 14% / 5 de 192 | 18% / 14 de 192 |
| ml | 34% | 35% / 8 de 203 | 31% / 21 de 203 | 35% / 34 de 203 |
| mr | 17% | 17% / 0 de 230 | 19% / 10 de 230 | 21% / 25 de 230 |
| ne | 29% | 30% / 7 de 169 | 27% / 10 de 169 | 32% / 24 de 169 |
| or | 20% | 20% / 2 de 216 | 21% / 10 de 216 | 21% / 20 de 216 |
| pa | 18% | 19% / 4 de 269 | 18% / 15 de 269 | 21% / 30 de 269 |
| ta | 21% | 20% / 1 de 175 | 25% / 8 de 175 | 21% / 17 de 175 |
| te | 20% | 20% / 1 de 200 | 22% / 12 de 200 | 24% / 31 de 200 |
| ur | 18% | 18% / 0 de 289 | 19% / 9 de 289 | 18% / 16 de 289 |

Para idiomas sin grabaciones FLEURS (brx, doi, kok, ks, mai, mni, sa, sat, sd) solo se reportan las diferencias frente al paquete de 16 bits, no el WER absoluto. Sindhi (sd) no tiene cifra de palabras erroneas porque las grabaciones usan escritura arabe y el modelo escribe en devanagari.

Rendimiento en telefono Dimensity 1200 con paquetes de 8 bits:

| Prueba | CPU (4 hilos) | GPU |
|---|---|---|
| Grabacion de 4,3 s, linea de comandos, segunda pasada en adelante | 0,6 s | 0,24 a 0,39 s |
| Grabacion de 30 s, linea de comandos | 2,5 s | 1,6 a 2,0 s |
| Primera grabacion tras abrir el paquete | 0,6 s | 0,8 a 0,9 s (107 MB enviados una vez) |
| En la app, odia hablado al microfono | 0,89 s | 0,83 s |

## Requisitos de hardware

- Tamano por paquete: 232 MB (16 bits), 118 MB (8 bits), 103 MB (6 bits), 88 MB (5 bits), 74 MB (4 bits) y 60 MB (3 bits).
- VRAM/RAM estimada: proporcional al tamano del paquete; los de 8 bits caben en cualquier movil moderno y los de 3-4 bits en dispositivos con menos de 100 MB disponibles para pesos.
- GPU probadas: Mali-G77 (Dimensity 1200) con paquetes de 8 bits; el primer uso envia 107 MB de pesos a la GPU.
- CPU: funciona con 4 hilos; 0,6 s para audio de 4,3 s y 2,5 s para audio de 30 s.
- Cabe en GPU de consumo sin problema por tamano, aunque no se documentan pruebas en A100, H100 ni RTX.
- Opciones de despliegue: formato XRT propio del autor, con ejecucion en linea de comandos y en app movil; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput en GPU movil: 0,24-0,39 s por grabacion de 4,3 s (segunda pasada en adelante).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndicConformer-xrt (este) | no disponible | no disponible | WER 13-35% en idiomas con FLEURS; 6 anchos de cuantizacion | MIT | Hugging Face, formato XRT |
| IndicConformer original (AI4Bharat) | no disponible | no disponible | referencia de 16 bits del que derivan estos paquetes | licencia del modelo base | Hugging Face, checkpoints originales |
| Otros ASR indicos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se distribuyen el codificador y la salida CTC; no se incluye el decodificador RNNT del modelo hibrido original.
- Los paquetes de 6, 5, 4 y 3 bits se derivan de los valores de 16 bits, no del checkpoint original, lo que acumula error de cuantizacion.
- En idiomas sin grabaciones FLEURS (brx, doi, kok, ks, mai, mni, sa, sat, sd) no hay cifra absoluta de palabras erroneas; solo comparaciones relativas frente al paquete de 16 bits.
- Sindhi (sd) escribe en devanagari mientras las grabaciones de referencia usan escritura arabe, por lo que no se puede comparar palabra a palabra.
- La evaluacion se hizo con solo 12 grabaciones por idioma, lo que da estimaciones con alta varianza.
- En la app solo se han probado odia, kannada y telugu; en linea de comandos del telefono, hindi, bengali, tamil y odia. El resto de idiomas no se ha ejecutado en telefono.
- La cuantizacion a 3 bits degrada notablemente algunos idiomas (por ejemplo, brx pasa de 11 a 149 palabras distintas de 242; ks de 20 a 182 de 374).
- Licencia MIT para los paquetes, pero los pesos base quedan bajo su licencia original; conviene verificar las condiciones del modelo de AI4Bharat para uso comercial.
- No se documentan sesgos, riesgo de alucinacion en texto ni limitaciones de contexto, al ser un modelo de voz.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/IndicConformer-xrt
- Modelos base de AI4Bharat: `ai4bharat/indicconformer_stt_<lang>_hybrid_ctc_rnnt_large` (referenciados en la model card; no se proporciona URL directa)
- Paper, blog, repositorio o demo adicionales: no disponible
