# Shokou1/sktts1.0beta

## Resumen

ShokouTTS 1.0 β (SkTTS) es un paquete de sintesis de voz para fonetica historica del chino, desarrollado por Shokou1 (ShokouP). No es un modelo entrenado desde cero: se trata de un reempaquetado de la version 1.0.0-beta que conserva congelado el backbone Kokoro-82M (82 millones de parametros) y anade control de pesos, modulos acusticos y una biblioteca de audio para sintetizar reconstrucciones foneticas del chino antiguo (old chinese) y el chino medio (middle chinese).

El problema que resuelve es la ausencia de herramientas de sintesis para reconstrucciones historicas del chino: en lugar de inferencia texto-a-voz libre, el sistema parte de planes de lectura con transcripciones IPA y contornos tonales cerrados, y genera audio para cada plan registrado. La version incluye 31.203 pares de audio masculino/femenino y 30 pistas de poesia en PCM sin perdida, un panel fijo de 300 pruebas, scripts de verificacion y paginas HTML de escucha comparativa.

Es relevante para linguistas historicos e investigadores en fonetica por su enfoque verificable: audio reproducible frente a un panel fijo, planes de pronunciacion explicitos y una licencia con restricciones de uso, aunque no hay ninguna evaluacion humana cerrada (MOS) ni benchmarks publicados. La precision historica de las reconstrucciones en si depende de las fuentes de las fonologias y no esta avalada por las metricas automaticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Kokoro-82M congelado mas modulos acusticos y control de pesos propios (pipeline text-to-speech) |
| Parametros totales | No disponible para el conjunto; backbone de 82M parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de sintesis de voz) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | lzh (chino antiguo), zh (chino) |
| Licencia | MITNC-1.0 (LicenseRef-MITNC-1.0, no OSI); backbone bajo Apache-2.0 |
| Formato de pesos | safetensors, PyTorch; biblioteca de audio en WAV/PCM sin perdida |
| Tamano del repositorio | 2,0 GB |
| Vozes | 6 tensores de voz |
| Panel fijo | 300 pruebas (239 caracteres, 9 esquemas) |
| Plan de lectura extendido | 31.203 grupos IPA y valores tonales |

## Arquitectura y entrenamiento

El sistema se construye sobre el backbone Kokoro-82M congelado, sin reentreinar en esta version; la model card indica explicitamente que "重新打包没有更新模型参数" (el reempaquetado no actualiza parametros del modelo). Sobre ese backbone se encajan seis tensores de voz, modulos acusticos y 12 pesos de control, junto con el codigo de publicacion de SkTTS v1.0.0-beta. No se describe en la informacion disponible ningun proceso de RLHF, DPO ni datos de entrenamiento propios.

La inferencia no admite conversion libre de caracteres a voz. El motor consume planes de lectura registrados (IPA y contorno tonal) y genera audio; el renderizador emparejado acepta planes registrados y el sintetizador de poesia usa R116 en modo continuo para quintillas de cinco caracteres con fonologia de Pan Wuyun. El paquete incluye scripts de verificacion (verify_full.py), pruebas de regresion (R110 como esquema por defecto de mono-silaba, R124 como contraste CPU de consonantes aspiradas afrofoneticas) y curvas de perdida.

## Capacidades

- Sintesis de voz de reconstrucciones foneticas del chino antiguo y del chino medio a partir de planes IPA y contornos tonales.
- Generacion de pares de voz masculina y femenina por plan registrado (31.203 pares en la biblioteca de voces).
- Lectura de poesia en quintillas de cinco caracteres con modo de tempo "clasico" y "alineado".
- Panel de referencia fijo de 300 pruebas divididas en 239 caracteres y 9 esquemas, con dos voces por prueba.
- Verificacion determinista en CPU mediante sumarios SHA-256 y comprobacion de limites de plan.
- Escucha comparativa en el navegador mediante paginas HTML con audio embebido (300 pruebas y poemas).
- Flujo de inferencia local con PyTorch y dependencias instalables, sin requerir API alojada ni pipeline de Transformers.
- No existe capacidad de conversion libre de texto a voz para caracteres arbitrarios ni de lectura de textos largos.

## Casos de uso

- Editorial linguistica y diccionarios historicos: generar pares de audio masculino y femenino para cada entrada IPA de un diccionario de chino medio, reutilizando los 31.203 planes registrados como base de consulta sonora.
- Investigacion en fonologia historica: comparar distintas reconstrucciones (por ejemplo, lectura plana del "dong" del chino medio frente a una lectura sin valor tonal preasignado del chino antiguo) sobre un mismo caracter y evaluar diferencias de sonoridad y ritmo.
- Docencia universitaria de linguistica china: usar las paginas HTML de escucha y el panel de 300 pruebas para que el alumnado compare los esquemas teoricos que defienden autores distintos.
- Validacion y control de calidad de un pipeline de sintesis: ejecutar `python sktts/render.py --panel --device cpu --verify` para comprobar la reproducibilidad frente a sumarios deterministas antes de publicar resultados.
- Recitacion de poesia en quintillas de cinco caracteres: generar lecturas de poemas con tempo clasico y alineado (por ejemplo, el poema "snow" en voz femenina) para analisis de ritmo prosodico.
- Archivo audiovisual de referencia: montar una biblioteca sin perdida de 62.406 clips de mono-silaba con scripts de seleccion (`atlas/pick.py`) que extraen un par por ID sin requerir PyTorch.
- Pruebas de regresion en CI de software acustico: fijar el panel y los parametros de control para detectar cambios en comportamiento entre versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que existe una "evaluacion" (`sktts/EVALUATION.md`) y curvas de perdida (`sktts/evaluation/loss.csv`), pero no presenta cifras comparativas de MMLU, MOS ni WER. Ademas, señala que el panel original se ha usado repetidamente en desarrollo y no puede considerarse una prueba ciega independiente.

## Requisitos de hardware

- Backbone de 82 millones de parametros: el repositorio incluye como entorno de referencia Windows x64, Python 3.10.20, PyTorch 2.12.1 y ejecucion en CPU; la model card no muestra requisitos de VRAM especificos.
- Para inferencia de un modelo de 82M, una cuantizacion en FP32 ocupa en torno a 328 MB de pesos; no hay guia oficial de peso/VRAM publicada, asi que las cifras concretas de consumo no estan disponibles.
- La ejecucion en CPU es viable y esta documentada (los ejemplos de la model card emplean `--device cpu`); los resultados pueden variar segun hardware, bibliotecas de paralelismo y entorno Python.
- No hay GPU recomendada indicada en la informacion; el texto menciona "original GPU" para las 300 muestras de referencia, sin especificar el modelo.
- Despliegue: scripts locales de Python (sktts/render.py, sktts/poetry.py, atlas/render_pair.py) y seleccion sin PyTorch con `atlas/pick.py`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShokouTTS 1.0 β | 82M (backbone) | No aplica | Sin datos de benchmarks; verificacion determinista del panel | MITNC-1.0 (backbone Apache-2.0) | Hugging Face, GitHub |
| hexgrad/Kokoro-82M | 82M | No aplica | No disponible | Apache-2.0 | Hugging Face |
| Otros modelos TTS de chino historico | No disponible | No aplica | No disponible | No disponible | No disponible |

No hay en la informacion proporcionada datos de rendimiento comparables para otros modelos de sintesis de chino historico; la unica referencia es el backbone Kokoro-82M, del que este paquete hereda el modelo base.

## Limitaciones y advertencias

- La licencia MITNC-1.0 incluye restricciones de uso a personas y no es una licencia OSI de codigo abierto; los materiales originales del upstream siguen sus propias condiciones (Apache-2.0 para Kokoro).
- No hay evaluacion de calidad humana (MOS) cerrada; las metricas automaticas de tono solo verifican que la sintesis respeta el plan y no establecen precision historica.
- Los esquemas de reconstruccion pueden diferir entre autores; aspiracias, finales de silaba, vocales centrales, timbre de voz y ritmo requieren revision auditiva.
- El sistema no admite inferencia libre de texto a voz: no realiza desambiguacion automatica de caracteres ni lectura de textos largos, solo sintetiza planes y datos registrados.
- La limitacion al idioma historico (lzh, zh) restringe el uso a esos dominios fonologicos.
- Riesgo de alucinacion relacionado con la confianza del usuario en una "pronunciacion historica": el audio es una reconstruccion ilustrativa, no una grabacion documentada.
- Los resultados pueden cambiar entre dispositivo CPU/GPU y entorno Python; los WAV de referencia de GPU y CPU se almacenan por separado porque las salidas suelen diferir entre dispositivos.
- Los modelos tienen 0 descargas y 0 likes en el momento de la consulta: el ecosistema es muy nuevo y no hay validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/Shokou1/sktts1.0beta
- Licencia: https://huggingface.co/Shokou1/sktts1.0beta/blob/main/LICENSE
- Aviso de licencia y atribucion: https://huggingface.co/Shokou1/sktts1.0beta/blob/main/NOTICE.md
- Fuentes de corpus: https://huggingface.co/Shokou1/sktts1.0beta/blob/main/sktts/SOURCES.md
- Backbone y modulos congelados: https://huggingface.co/Shokou1/sktts1.0beta/blob/main/sktts/vendor/UPSTREAM.md
- Repositorio GitHub (version 1.0.0-beta): https://github.com/ShokouP/ShokouTTSv0.5/releases/tag/v1.0.0-beta
- Codigo de la version anterior: https://github.com/ShokouP/ShokouTTSv0.5/tree/db7803a495ec3532cec9c60ab9dd4b5472b79c9a
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
