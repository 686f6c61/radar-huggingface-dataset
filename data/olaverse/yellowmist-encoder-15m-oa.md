# olaverse/YellowMIST-Encoder-15M-OA

## Resumen

YellowMIST-Encoder-15M-OA es un encoder de caracteres de pequeno tamano (15.014.928 parametros) desarrollado por olaverse, pensado como modelo base para fine-tuning en tareas de texto en dispositivo (on-device). Cubre un grupo de 17 idiomas escritos en alfabetos griego, hebreo, georgiano, armenio y thaana, incluyendo variedades historicas como el griego antiguo (`grc_Grek`), el hebreo biblico (`hbo_Hebr`) o el siríaco (`syr_Syrc`, `aii_Syrc`), ademas de lenguas minoritarias como el tamazight en tifinagh (`tzm_Tfng`) o el nko (`nqo_Nkoo`).

El modelo emplea una arquitectura hibrida propietaria denominada Dew, con 6 capas en patron `GGAGGA`: cuatro capas bidireccionales de Gated DeltaNet (memoria de tamano fijo leida en ambas direcciones) y dos capas de atencion, cada una con un bloque feed-forward SwiGLU denso. Con un tamano oculto de 320 y contexto de entrenamiento de 512 caracteres, el modelo opera a nivel de caracter (code points NFC), por lo que no necesita tokenizer y es robusto ante variaciones de ortografia, diacriticos y marcas de tono.

Su relevancia actual radica en dos factores: por un lado, el enfoque character-level elimina la dependencia de vocabularios especificos y permite manejar alfabetos poco representados en tokenizadores BPE convencionales; por otro lado, su tamano reducido (60 MB en fp32, unos 15 MB en int8) lo hace candidato a despliegue en movil o navegador para tareas de puntuacion, mayusculas, restauracion de marcas y segmentacion de palabras. No es un modelo generativo: es un encoder enmascarado tipo BERT que etiqueta o corrige texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew hybrid encoder (Gated DeltaNet bidireccional + atencion, patron `GGAGGA`, 6 capas) |
| Parametros totales | 15.014.928 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 caracteres en entrenamiento; admite textos mas largos en inferencia |
| Tipos de cuantizacion | fp32 (60 MB); int8 mencionado (unos 15 MB) pero no exportado aun |
| Idiomas soportados | 17: aii, div, ell, grc, hbo, heb, hye, hyw, kat, nqo, pnt, rmn, syc, syr, tzm, xmf, ydd |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; exportacion a ONNX disponible via la libreria `yellowmist` |

## Arquitectura y entrenamiento

La arquitectura Dew combina capas de Gated DeltaNet (un tipo de atencion lineal con estado recurrente de tamano fijo) con capas de atencion clasica, intercaladas en el patron `GGAGGA` sobre 6 capas. Las capas DeltaNet se leen en ambas direcciones para dotar al encoder de contexto bidireccional, mientras que las dos capas de atencion aportan interacciones globales. Cada capa incorpora un bloque feed-forward SwiGLU denso. El tamano oculto es 320 y el primer token de cada secuencia es una etiqueta de idioma (`<|lang:xxx_Xxxx|>`), lo que permite condicionar el modelo al idioma sin tokenizer.

El entrenamiento usa un objetivo de caracteres enmascarados: se ocultan spans de 3 caracteres en el 15% de las posiciones y el modelo debe rellenarlos. Los datos provienen del corpus YellowMIST (texto web y de chat con filtrado de licencias), con 2.46B caracteres unicos en este grupo linguistico. El modelo se entreno sobre 8.0B caracteres en 122.070 pasos con batches de 128 x 512. Las lenguas pequenas se repiten como maximo 4 veces y el ingles se limita a un cuarto del texto de entrenamiento. En un piloto de 3 semillas sobre datos de Africa Occidental, la arquitectura Dew supero a un transformer encoder del mismo tamano en todas las pruebas (caracteres enmascarados 65,89 ± 0,13 frente a 64,43 ± 0,19; restauracion de marcas 82,89 ± 0,04 frente a 82,44 ± 0,02).

## Capacidades

- Relleno de caracteres enmascarados (fill-mask) a nivel de caracter, sin tokenizer.
- Deteccion de cambios de codigo (code-switching) entre idiomas del grupo.
- Segmentacion de palabras (word segmentation) y boundaries.
- Autocorreccion y restauracion de marcas de tono o diacriticos.
- Restauracion de puntuacion y mayusculas.
- Etiquetado de idioma por palabra y NER de alcance pequeno.
- Codificacion contextual bidireccional: produce un vector por caracter.
- Soporte de contexto multilinguistico con etiqueta de idioma explicita.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso.

## Casos de uso

- Puntuacion automatica en textos sin puntuar: fine-tuning de una cabeza sobre las representaciones por caracter para insertar comas y puntos en transcripciones o subtitulos, aprovechando la ventana de 512 caracteres y el bajo coste de inferencia.
- Restauracion de diacriticos en griego y otras lenguas con marcas: el modelo logra un 97,8% de palabras correctas en la sonda de restauracion de marcas, adecuado para normalizar texto introducido sin acentos.
- Segmentacion de palabras en lenguas sin espacios o con escritura continua (por ejemplo, thaana o siríaco): fine-tuning de una cabeza de etiquetado por caracter para insertar limites de palabra.
- Deteccion de code-switching en chat multilingue: clasificacion por palabra del idioma en conversaciones que mezclan griego, hebreo o georgiano con ingles, util para enrutado en sistemas de atencion al cliente.
- Correccion ortografica en dispositivo: al ocupar unos 15 MB en int8, puede integrarse en teclados moviles o extensiones de navegador para autocorrect en alfabetos minoritarios.
- Etiquetado NER ligero en textos historicos o religiosos (griego antiguo, hebreo biblico, siríaco): identificacion de entidades en corpus digitalizados donde los modelos multilingues grandes fallan por falta de cobertura de tokenizer.
- Normalizacion de mayusculas en pipelines de OCR: restauracion de mayusculas (F1 de 65,2 de media) en texto extraido de documentos escaneados en estos alfabetos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre documentos held-out (nunca vistos en entrenamiento). La media global de caracteres enmascarados correctamente es del 73,2%.

| Idioma | Caracteres enmascarados % | Restauracion de marcas % | Puntuacion F1 | Mayusculas F1 | Caracteres unicos |
|---|---|---|---|---|---|
| `ell_Grek` | 84,1 | 95,6 | 50,8 | 75,3 | 330M |
| `heb_Hebr` | 68,7 | – | 43,8 | 75,1 | 383M |
| `kat_Geor` | 82,0 | – | 61,5 | 73,5 | 329M |
| `hye_Armn` | 85,7 | – | 75,9 | 86,6 | 305M |
| `div_Thaa` | 83,6 | 99,9 | 89,8 | 48,7 | 275M |
| `ydd_Hebr` | 81,9 | – | 48,5 | 69,4 | 304M |
| `hyw_Armn` | 72,9 | – | 55,9 | 83,6 | 298M |
| `grc_Grek` | 77,2 | – | 44,0 | 73,7 | 129M |
| `hbo_Hebr` | 76,8 | – | 2,0 | 80,9 | 92M |
| `syr_Syrc` | 68,6 | – | 66,7 | 71,4 | 3M |
| `syc_Syrc` | – | – | – | – | 3M |
| `xmf_Geor` | 37,9 | – | 21,1 | 0,0 | 1M |
| `tzm_Tfng` | – | – | 50,0 | 0,0 | 3M |
| `aii_Syrc` | 63,8 | – | 52,9 | 93,3 | 3M |
| `nqo_Nkoo` | – | – | – | – | <1M |
| `pnt_Grek` | 69,1 | – | 0,0 | 80,7 | 1M |
| `rmn_Grek` | – | – | – | – | <1M |

Comparacion de arquitectura en piloto de 3 semillas sobre datos de Africa Occidental (mismo tamano, datos y pasos):

| Modelo (15M) | Caracteres enmascarados | Restauracion de marcas | Puntuacion F1 | Mayusculas F1 |
|---|---|---|---|---|
| Dew hybrid (esta arquitectura) | 65,89 ± 0,13 | 82,89 ± 0,04 | 36,67 ± 0,35 | 59,07 ± 0,59 |
| Transformer encoder | 64,43 ± 0,19 | 82,44 ± 0,02 | 34,33 ± 1,10 | 57,07 ± 1,44 |

## Requisitos de hardware

- VRAM para inferencia: inferior a 1 GB en fp32 (60 MB de pesos); en int8 rondaria los 15 MB, aunque ese fichero aun no esta exportado.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada; el modelo cabe en CPU y en GPUs integradas.
- Cabe en GPU consumer y en dispositivos moviles: disenado explicitamente para on-device.
- Opciones de despliegue: `transformers` con el paquete `dew` (`pip install "dew-lm[hf]"`), libreria `yellowmist` (`pip install yellowmist`), exportacion a ONNX via `yellowmist`.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, la inferencia en CPU es viable en tiempo real para textos de cientos de caracteres.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Encoder-15M-OA | 15,0M | 512 caracteres | Character-level, hibrido Dew | apache-2.0 | Hugging Face |
| Transformer encoder 15M (referencia interna del piloto) | ~15M | no disponible | Tokenizer BPE, atencion clasica | no disponible | no disponible |
| Encoders multilingues tipo XLM-R base | ~278M | 512 tokens | Tokenizer SentencePiece, transformer | MIT | Hugging Face |

La comparativa con XLM-R se ofrece como referencia de categoria (encoder multilingue de proposito general), pero no se han publicado resultados de benchmarks cruzados en la informacion disponible. El modelo comparable directo es el transformer encoder del piloto interno, sobre el que Dew muestra mejoras consistentes en todas las metricas.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce representaciones o etiquetas; no puede usarse para chat ni generacion de texto.
- Cobertura desigual: lenguas con menos de 1M caracteres (`nqo_Nkoo`, `rmn_Grek`) no tienen resultados estables; `xmf_Geor` muestra un rendimiento bajo (37,9% en caracteres enmascarados y 0,0 en mayusculas).
- `hbo_Hebr` obtiene F1 de puntuacion de 2,0, lo que sugiere un fallo en esa sonda concreta; no debe asumirse un rendimiento similar al resto de lenguas.
- Sesgos: el corpus YellowMIST proviene de web y chat, con posibles sesgos de dominio y de registro; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: bajo en sentido estricto (no genera), pero puede producir etiquetas incorrectas en texto fuera de dominio o en alfabetos no cubiertos.
- Contexto limitado a 512 caracteres en entrenamiento; textos mas largos requieren troceado y pueden degradar la coherencia entre fragmentos.
- El modelo base requiere fine-tuning para tareas concretas; no se recomienda su uso directo en produccion sin una cabeza entrenada.
- La licencia apache-2.0 permite uso comercial, pero el filtrado de licencias del corpus de entrenamiento no se detalla en la informacion disponible.
- La cuantizacion int8 esta anunciada pero no exportada; el despliegue en dispositivo requiere convertir los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-OA
- Documentacion de la libreria yellowmist: https://olaverse-labs.github.io/yellowmist/
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
