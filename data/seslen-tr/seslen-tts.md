# seslen-tr/seslen-tts

## Resumen

Seslen TTS es un modelo de síntesis de voz (text-to-speech) en turco desarrollado por seslen-tr, diseñado para ejecutarse íntegramente en CPU mediante ONNX Runtime, sin dependencias de PyTorch. Está construido como un estudiante destilado de la arquitectura StyleTTS2, entrenado a partir de datos generados con VoxCPM2, y ofrece 16 voces distintas con 9 emociones configurables, incluyendo voces adultas, juveniles, infantiles, de ancianos y de personajes de dibujos animados.

El modelo destaca por su enfoque en la prosodia del turco: aplica correctamente el acento léxico y la entonación interrogativa del idioma, aspectos habitualmente problemáticos en sistemas TTS multilingües genéricos. Se distribuye como un conjunto de archivos ONNX (un codificador de texto de 78 MB y un decodificador iSTFTNet de 247 MB) acompañados de vectores de estilo precalculados para las combinaciones voz-emoción.

Su relevancia radica en la combinación de bajo requisito de hardware (inferencia en CPU sin GPU), licencia abierta CC-BY-SA-4.0 y soporte nativo de las particularidades fonéticas del turco. El paquete Python asociado (seslen-tts) gestiona la normalización de texto, la selección de voz y la generación de audio a 24 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (estudiante destilado): codificador de texto + PL-BERT turco + predictor de duración, decodificador iSTFTNet |
| Parametros totales | no disponible (pesos ONNX: 78 MB codificador + 247 MB decodificador; 356 MB adicionales para el verificador opcional) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; procesa texto por fragmentos) |
| Tipos de cuantizacion | ONNX en precisión original; el verificador opcional (denetim.onnx) se distribuye en 8 bits |
| Idiomas soportados | turco (tr) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX (.onnx) + vectores de estilo en .npz + metadatos JSON |

## Arquitectura y entrenamiento

Seslen TTS sigue la arquitectura StyleTTS2 en configuración de estudiante destilado. El pipeline se divide en dos módulos ONNX: `metin.onnx` (codificador de texto con PL-BERT adaptado al turco y predictor de duración) y `ses.onnx` (decodificador iSTFTNet que convierte características alineadas, vectores de estilo, tono y entonación interrogativa en audio a 24 kHz). Los vectores de estilo (256 dimensiones) están precalculados en `stiller.npz` para las 16 voces y 9 emociones.

El entrenamiento se realizó sobre datos sintéticos generados con VoxCPM2, con voces diseñadas artificialmente (no corresponden a personas reales). El modelo incorpora módulos específicos para el turco: normalización de texto (números, horas, abreviaturas) mediante `turkce-normalize` y modelado del acento léxico mediante `turkce-vurgu`. Incluye además un verificador de calidad opcional (`denetim.onnx`, 356 MB, 8 bits) basado en un modelo CTC turco derivado de `mpoyraz/wav2vec2-xls-r-300m-cv8-turkish` (XLS-R 300M + Common Voice 8.0 turco, Apache-2.0).

## Capacidades

- Síntesis de voz en turco a 24 kHz con 16 voces distintas (adultas, juveniles, infantiles, ancianos y personajes de dibujos animados).
- Control de 9 emociones por voz mediante vectores de estilo de 256 dimensiones.
- Acento léxico turco correcto y entonación interrogativa modelada explícitamente.
- Normalización automática de texto: horas, números y abreviaturas se convierten a su forma hablada.
- Ejecución en CPU con ONNX Runtime, sin necesidad de PyTorch ni GPU.
- Modo de verificación de calidad opcional (`Seslen(denetim=True)`) con reconocimiento CTC turco.
- Detección automática de tono en varias voces (ton otomatik).
- Estilo de narración de cuentos automático en la voz Fatma (masal üslubu).
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo TTS puro).

## Casos de uso

- Atención al cliente telefónica automatizada: el modelo puede generar respuestas habladas en turco con voces adultas creíbles (Ayşe, Serdar) y emociones ajustables (neutro, amable, advertencia), integrándose en centralitas IVR o asistentes de voz para mercados turcos.
- Audiolibros y narración de cuentos: la voz Fatma incluye un estilo de narración automático, y las voces infantiles (Elif, Can, Ece) permiten producir contenido infantil con personajes diferenciados sin necesidad de locutores humanos.
- Accesibilidad para personas con discapacidad visual: al ejecutarse en CPU sin GPU, puede desplegarse en dispositivos de bajo coste para leer en voz alta correos, noticias o documentos en turco con prosodia correcta.
- Generación de contenido para medios y publicidad: las 16 voces y 9 emociones permiten producir locuciones para vídeos, anuncios o podcasts en turco de forma rápida y reproducible, sin costes de estudio de grabación.
- Prototipado de asistentes de voz en turco: el paquete Python `seslen-tts` facilita integrar el modelo en prototipos de asistentes conversacionales, con normalización de horas y números que evita errores típicos de lectura.
- Sistemas de navegación y avisos en vehículos: la inferencia en CPU y el bajo consumo de memoria permiten desplegar avisos hablados en turco (advertencias, indicaciones) en sistemas embebidos o vehículos sin GPU.
- Do-blaje y previsualización de contenidos: las voces de personajes de dibujos animados (Koca, Pıtırcık, Fırfır, Kara) sirven para generar pistas preliminares de doblaje en turco antes de la producción final.

## Benchmarks y rendimiento

La model card incluye mediciones UTMOS (evaluación automática de calidad de voz) para algunas voces:

| Voz | Perfil | UTMOS |
|---|---|---|
| nehir | joven mujer, clara y viva | 3,08 |
| ege | joven hombre, profunda y cálida | 3,82 |
| ayse | mujer madura, transmite confianza | 4,01 |
| serdar | hombre maduro, autoritario pero cercano | 3,46 |
| zeynep | chica joven | no disponible (tabla truncada) |
| resto de voces | no disponible | no disponible |

No se han publicado resultados de benchmarks comparativos (MOS, WER, RTF) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB (inferencia en CPU con ONNX Runtime; el conjunto de pesos principales ocupa aproximadamente 325 MB en disco y en memoria).
- GPU recomendadas: no requiere GPU; opcionalmente puede ejecutarse en GPU con ONNX Runtime, pero no está documentado.
- Cabe en cualquier equipo consumer: sí, en CPU convencionales; el tamaño de los modelos ONNX (78 MB + 247 MB) permite ejecución en portátiles y dispositivos embebidos.
- Opciones de despliegue: paquete Python `seslen-tts` (instalación con `pip install "seslen-tts[hepsi]"`), ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS).
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Verificador opcional: añade 356 MB (8 bits) si se activa `Seslen(denetim=True)`.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Voces/emociones | Ejecución | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Seslen TTS | StyleTTS2 destilado (ONNX) | turco | 16 voces × 9 emociones | CPU (ONNX Runtime) | CC-BY-SA-4.0 | Hugging Face + paquete Python |
| StyleTTS2 (original) | TTS neuronal | inglés principalmente | voces configurables | GPU recomendada (PyTorch) | MIT (código) | GitHub |
| VoxCPM2 | TTS generativo | multilingüe | no disponible | GPU | no disponible | no disponible |
| XTTS v2 (Coqui) | TTS multilingüe | 17 idiomas (incluye turco) | clonación de voz | GPU recomendada | Coqui Public Model License | Hugging Face |

No se dispone de datos comparativos de rendimiento (MOS/UTMOS) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente en turco: no soporta otros idiomas.
- Las voces son diseñadas artificialmente (no corresponden a personas reales), lo que limita su uso en contextos que exijan voces con identidad real.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero exige atribución y compartir derivados bajo la misma licencia; revisar implicaciones para productos propietarios.
- Riesgo de alucinación fonética en textos con abreviaturas, extranjerismos o símbolos no cubiertos por la normalización; el verificador opcional puede mitigar este riesgo.
- La tabla de UTMOS está parcialmente truncada en la información disponible; no hay mediciones publicadas para todas las voces.
- No hay datos publicados de latencia, throughput ni consumo de memoria en producción.
- El paquete Python ha tenido múltiples versiones (0.3.0 a 0.3.16) con cambios en el código de paquete (no en los pesos); se recomienda usar la versión ≥ 0.3.16 para la normalización y prosodia más recientes.
- El verificador opcional depende de un modelo externo (wav2vec2 XLS-R 300M turco, Apache-2.0) con su propia licencia.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con datos sintéticos, la diversidad de acentos y registros del turco puede ser limitada.

## Enlaces

- Hugging Face: https://huggingface.co/seslen-tr/seslen-tts
- Repositorio GitHub del paquete: https://github.com/seslen-tr/seslen-tts
- Changelog: https://github.com/seslen-tr/seslen-tts/blob/main/CHANGELOG.md
- Ejemplos de audio: https://huggingface.co/seslen-tr/seslen-tts/resolve/main/ornekler/ayse.wav (y equivalentes para el resto de voces)
- Modelo base del verificador: `mpoyraz/wav2vec2-xls-r-300m-cv8-turkish` (Apache-2.0)
