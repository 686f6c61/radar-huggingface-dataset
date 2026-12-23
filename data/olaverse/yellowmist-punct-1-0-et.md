# olaverse/YellowMIST-Punct-1.0-ET

## Resumen

YellowMIST-Punct-1.0-ET es un modelo de restauracion de puntuacion y mayusculas (punctuation restoration y truecasing) desarrollado por olaverse. Se trata de un modelo encoder character-level de aproximadamente 15 millones de parametros, afinado a partir de YellowMIST-Encoder-15M-ET, que anade dos cabezas de clasificacion: una para predecir el signo de puntuacion tras cada caracter (ninguno, punto, coma, interrogacion, exclamacion) y otra para determinar si el caracter debe ir en mayuscula.

El modelo resuelve el problema de texto sin puntuacion ni mayusculas, tipico de salidas de speech-to-text o mensajes rapidos de chat. Su relevancia radica en que es un modelo muy pequeno (14,98 M de parametros, repo de 0,4 GB) disenado para ejecucion on-device en CPU mediante ONNX Runtime, con soporte especifico para escritura etiopica (Ge'ez) y los idiomas amharico (amh) y tigrina (tir), incluyendo sus marcas propias como ። y ፣.

Al ser character-level, no depende de un tokenizador que pueda romperse con ortografias inusuales o marcas tonales ausentes, y su licencia Apache 2.0 permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder character-level con dos cabezas de token classification (puntuacion y mayusculas) |
| Parametros totales | 14.979.735 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 255 caracteres por pieza (el texto largo se corta en espacios) |
| Tipos de cuantizacion | ONNX int8 (model.int8.onnx); pesos PyTorch y safetensors en el repo |
| Idiomas soportados | amharico (amh), tigrina (tir), escritura etiopica (Ge'ez) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento

El modelo parte de YellowMIST-Encoder-15M-ET, un encoder character-level de 15 M de parametros, y le anade dos cabezas pequenas: una que clasifica el signo de puntuacion que sigue a cada caracter entre cinco clases (none, period, comma, question, exclaim) y otra que predice si el caracter es mayuscula. Al operar sobre caracteres, evita problemas de tokenizacion con ortografias poco frecuentes y marcas tonales ausentes. El modelo incluye un token especial de idioma (`<|lang:amh_Ethi|>`) para seleccionar el conjunto de glifos y reglas de mayusculas correspondiente.

El entrenamiento consistio en 40.000 pasos con lotes de 64 piezas de hasta 256 caracteres extraidas del corpus YellowMIST (aproximadamente 20 M de caracteres por idioma), con la puntuacion eliminada y el texto en minusculas. Los idiomas se muestrearon proporcionalmente al tamano de su texto elevado a la potencia 0,3. Como detalle de diseno, los signos `;` y `:` se aprenden como comas (salvo el signo de interrogacion griego), y las comillas, parentesis y guiones se dejan intactos.

## Capacidades

- Restauracion de puntuacion: inserta el punto, coma, interrogacion o exclamacion tras cada caracter, usando las marcas propias de cada idioma (por ejemplo, ። y ፣ para amharico).
- Truecasing: predice mayusculas palabra por palabra cuando la escritura las admite (en escrituras sin caja, como la etiopica, esta cabeza no aplica).
- Procesamiento character-level: tolera ortografias inusuales y marcas tonales ausentes sin depender de un tokenizador.
- Multilingue dentro de la escritura etiopica: soporta amharico y tigrina con seleccion de idioma via token especial.
- Ejecucion on-device: inferencia en CPU con ONNX Runtime, pensada para dispositivos con recursos limitados.
- Integracion via libreria `yellowmist` (Python, JavaScript y CLI) o directamente con ONNX Runtime.
- No soporta tool calling, agentes, vision, audio ni modos de razonamiento: es un modelo de clasificacion de tokens, no generativo.

## Casos de uso

- Postprocesado de speech-to-text en amharico y tigrina: las salidas de ASR suelen venir sin puntuacion ni mayusculas; el modelo restaura ambos de forma local en CPU, sin enviar el texto a la nube.
- Normalizacion de mensajes de chat: mensajes rapidos escritos sin puntuacion pueden pasarse por el modelo antes de almacenarse o mostrarse en un historial, mejorando la legibilidad.
- Subtitulado y transcripcion de video: al dividir el texto en piezas de hasta 255 caracteres por espacios, se puede puntuar cada fragmento de subtitulo antes de renderizarlo.
- Indexacion y busqueda de texto: la puntuacion restaurada mejora la segmentacion en frases para motores de busqueda o pipelines de NLP sobre corpus amharicos y tigrinas.
- Preparacion de datos para entrenamiento: textos crudos sin puntuar pueden normalizarse antes de alimentar otros modelos o de construir datasets paralelos.
- Aplicaciones de accesibilidad: lectura en voz alta con pausas correctas requiere puntuacion; el modelo la restaura localmente en dispositivos de bajo consumo.
- Integracion en pipelines de edicion: como paso previo a correccion ortografica o traduccion, donde la falta de puntuacion degrada la calidad de la salida.

## Benchmarks y rendimiento

Resultados sobre documentos web held-out del corpus YellowMIST (nunca usados en entrenamiento), con entrada en minusculas y sin puntuacion. El F1 de puntuacion solo cuenta como acierto si la marca es la correcta en la posicion correcta.

| Idioma | F1 puntuacion | F1 mayusculas | Marcas en test |
|---|---|---|---|
| `tir_Ethi` | 83,1 % | – (escritura sin caja) | 1398 |
| `amh_Ethi` | 57,9 % | – (escritura sin caja) | 1369 |
| Media | 70,5 % | – | – |

Comparativa frente a `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase` (XLM-RoBERTa, unas 18 veces mas grande), sobre el mismo subconjunto de 200 piezas por idioma:

| Idioma | Este modelo, puntuacion | XLM-R, puntuacion | Este modelo, mayusculas | XLM-R, mayusculas | Marcas comparadas |
|---|---|---|---|---|---|
| `amh_Ethi` | 62,0 % | 55,1 % | – | – | 469 |

## Requisitos de hardware

- VRAM estimada: al ser un modelo de 15 M de parametros en int8, el peso ronda los 15 MB; la inferencia puede ejecutarse enteramente en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier tarjeta consumer (incluso integradas) sirve.
- Cabe en cualquier dispositivo: movil, Raspberry Pi, navegador via ONNX Runtime Web.
- Opciones de despliegue: ONNX Runtime (recomendado por el autor), libreria `yellowmist` (Python/JS/CLI), PyTorch para fine-tuning.
- Latencia y throughput: no disponibles en la informacion proporcionada; el diseno on-device y el tamano int8 sugieren latencias de milisegundos por pieza de 255 caracteres en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-ET | 14,98 M | 255 caracteres | amh, tir (escritura etiopica) | Apache 2.0 | Character-level, on-device, int8 ONNX |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278 M (XLM-R base) | 512 tokens | Multilingue amplio | no disponible en la informacion | Token-level, ~18x mas grande; 55,1 % F1 en amh frente a 62,0 % de este modelo |
| YellowMIST-Punct-1.0 (repo principal) | mismo modelo | 255 caracteres | varios grupos de escritura | Apache 2.0 | Version agregada que incluye la carpeta ET/ con los mismos archivos |

## Limitaciones y advertencias

- Ventana de contexto muy corta: 255 caracteres por pieza; el texto largo debe cortarse por espacios, lo que puede perder contexto entre fragmentos.
- F1 de puntuacion moderado en amharico (57,9 % en test completo, 62,0 % en el subconjunto comparativo): no es apto para usos donde un error de puntuacion sea critico sin revision humana.
- `;` y `:` se aprenden como comas; no distingue esos signos.
- Comillas, parentesis y guiones no se restauran (se dejan como estan).
- Solo cubre dos idiomas de la escritura etiopica; no es un modelo multilingue general.
- En escrituras sin caja (como la etiopica) la cabeza de mayusculas no aplica.
- Riesgo de insercion erronea de marcas en textos ya puntuados: el modelo asume entrada sin puntuacion ni mayusculas.
- El repo original ha sido movido a `olaverse/YellowMIST-Punct-1.0` (carpeta `ET/`); este repositorio se mantiene solo por compatibilidad con versiones antiguas de la libreria.
- Licencia Apache 2.0: uso comercial permitido sin restricciones adicionales conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-ET
- Repo principal (misma version, carpeta ET/): https://huggingface.co/olaverse/YellowMIST-Punct-1.0/tree/main/ET
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-ET
- Modelo comparable XLM-RoBERTa: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
