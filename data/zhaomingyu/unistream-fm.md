# zhaomingyu/unistream-fm

## Resumen

`zhaomingyu/unistream-fm` es un repositorio de Hugging Face creado el 17 de diciembre de 2026 por el usuario `zhaomingyu`. El repositorio tiene un tamano de 0.0 GB, cero descargas y cero likes, y no incluye pipeline, licencia ni idiomas declarados en los metadatos. La model card adjunta no describe un modelo de lenguaje ni un modelo de IA generativa de texto: el README corresponde integramente a **FlowDec**, un codec de audio de banda completa a 48 kHz presentado en ICLR 2025, con checkpoints FlowDec-75m y FlowDec-25s y codecs base NDAC-75 y NDAC-25.

FlowDec combina entrenamiento de codec no adversarial con un postfiltro estocastico basado en un metodo novedoso de *conditional flow matching*. El objetivo es comprimir y reconstruir audio general de banda completa (no solo voz) manteniendo alta calidad perceptual, un problema donde los codecs neuronales tradicionales entrenados con perdidas adversariales suelen introducir artefactos. La relevancia actual del repositorio es limitada: el identificador `unistream-fm` no coincide con el contenido de la model card (FlowDec), el repo esta vacio en cuanto a pesos y no hay evidencia de que sea un modelo desplegable tal como esta publicado.

Dado que la informacion disponible es escasa y parcialmente contradictoria (nombre del repo frente a contenido del README), esta ficha documenta lo que consta y marca explicitamente como "no disponible" todo lo que no aparece en las fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec de audio neuronal con postfiltro estocastico basado en conditional flow matching (segun la model card de FlowDec) |
| Parametros totales | 75M (FlowDec-75m) y 25M (FlowDec-25s), segun los nombres de checkpoint citados; no se detalla el desglose |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (audio general a 48 kHz, no ligado a idiomas) |
| Licencia | CC BY-NC 4.0 para la mayor parte del proyecto; componentes derivados bajo MIT y Apache 2.0 (conditional-flow-matching, sgmse, BioinfoMachineLearning, audiotools, descript-audio-codec, NCSN++) |
| Formato de pesos | Checkpoints descargables desde GitHub Releases (checkpoints.zip); formato concreto no disponible |

## Arquitectura y entrenamiento

Segun la model card, FlowDec es un codec de audio de banda completa para audio general muestreado a 48 kHz. Combina un entrenamiento de codec no adversarial con un postfiltro estocastico basado en conditional flow matching. El postfiltro modela la distribucion de la senal limpia condicionada a la salida del codec, lo que permite mejorar la calidad perceptual sin recurrir a perdidas adversariales. La model card menciona un parametro `sigma_y` dependiente de la frecuencia (seccion 3.5 del paper) y una heuristica para un `sigma_y` global (apendice A.1), calculables con el script `scripts/estimate_flowdec_params.py`.

El entrenamiento se configura con Hydra y requiere preparar un dataset propio: pre-procesar audio limpio con un codec base preentrenado (por ejemplo NDAC-75 o NDAC-25), guardar los pares como ficheros `.wav` y listar las rutas en ficheros de texto separados por comas (`train.txt`, `validation.txt`, `test.txt`). El repositorio no incluye datasets de entrenamiento, validacion ni test; las configuraciones en `config/` usan un datamodule dummy (`config/datamodule/example.yaml`). El comando de entrenamiento de ejemplo es `python train.py --config-name flowdec_75m`. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO (no aplica a un codec de audio).

## Capacidades

- Compresion y reconstruccion de audio general de banda completa a 48 kHz (no limitado a voz).
- Postfiltrado estocastico basado en conditional flow matching para mejorar la calidad perceptual de la salida del codec.
- Codecs base NDAC-75 y NDAC-25 como componentes subyacentes, con checkpoints publicados.
- Estimacion automatica de `sigma_y` dependiente de la frecuencia mediante script auxiliar.
- Entrenamiento configurable con Hydra y datamodule personalizable.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo thinking.
- No se documenta soporte multilingue (es un codec de audio, no un modelo de lenguaje).

## Casos de uso

- Compresion de audio general para almacenamiento o transmision: FlowDec opera a 48 kHz sobre audio general, por lo que puede usarse como codec de banda completa en pipelines donde se prioriza la calidad perceptual sobre la tasa de bits.
- Reconstruccion de audio con postfiltro perceptual: el postfiltro estocastico permite mejorar la calidad de la salida del codec base (NDAC-75 o NDAC-25) sin entrenar con perdidas adversariales, util en produccion de contenido donde los artefactos del codec son criticos.
- Investigacion en codecs neuronales: el repositorio incluye configuraciones de entrenamiento y scripts de estimacion de parametros, lo que lo hace adecuado como base para experimentos academicos sobre conditional flow matching aplicado a audio.
- Pre-procesado de datasets de audio: los codecs NDAC preentrenados pueden usarse para generar pares limpio/codec necesarios para entrenar FlowDec u otros postfiltros.
- Evaluacion comparativa de codecs: los checkpoints FlowDec-75m, FlowDec-25s, NDAC-75 y NDAC-25 permiten comparar variantes de distinto tamano en tareas de compresion de audio.
- Prototipado de pipelines de audio en PyTorch: la model card indica un entorno Python 3.10 con PyTorch y CUDA (se cita `cu126`), y un notebook `demo.ipynb` para inferencia con checkpoints preentrenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper de ICLR 2025 (`https://openreview.net/forum?id=uxDFlPGRLX`) y a la pagina de demo (`https://sp-uhh.github.io/FlowDec/`) para resultados, pero no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Los checkpoints citados son de 75M y 25M parametros, lo que sugiere requisitos modestos, pero no se confirma.
- GPU recomendadas: no disponible. La model card menciona instalacion con CUDA (`cu126` como ejemplo), sin especificar GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplica a un codec de audio). El despliegue documentado es inferencia en PyTorch mediante `demo.ipynb` y entrenamiento con `train.py`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros codecs de audio (por ejemplo EnCodec, DAC o SoundStream) ni datos de rendimiento que permitan una comparacion cuantitativa. El propio repositorio cita `descript-audio-codec` como dependencia con licencia MIT, pero no ofrece una comparativa de resultados.

## Limitaciones y advertencias

- El repositorio `zhaomingyu/unistream-fm` tiene 0.0 GB y no contiene pesos; los checkpoints de FlowDec se descargan desde GitHub Releases, no desde Hugging Face.
- La model card adjunta describe FlowDec (ICLR 2025), no un modelo llamado `unistream-fm`; existe una discrepancia entre el identificador del repositorio y el contenido, por lo que no se puede confirmar que el repositorio corresponda realmente a FlowDec.
- La licencia principal es CC BY-NC 4.0, que **prohibe el uso comercial** de la mayor parte del proyecto; algunos componentes derivados tienen licencias MIT o Apache 2.0, pero el conjunto no es apto para produccion comercial sin revisar cada componente.
- No se proporcionan datasets de entrenamiento, validacion ni test; el entrenamiento requiere preparar datos propios con un codec preentrenado.
- No hay datos de benchmarks, latencia, VRAM ni calidad perceptual en la informacion disponible.
- El repositorio tiene cero descargas y cero likes y fue creado y actualizado el mismo dia (17 de diciembre de 2026), lo que indica que no hay evidencia de uso o validacion por la comunidad.
- No se declaran idiomas ni pipeline en los metadatos de Hugging Face.
- Riesgo de alucinacion y sesgos: no aplica directamente a un codec de audio, pero no se documenta ningun analisis de sesgos en la informacion disponible.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/zhaomingyu/unistream-fm
- Paper (ICLR 2025, OpenReview): https://openreview.net/forum?id=uxDFlPGRLX
- PDF del paper: https://openreview.net/pdf?id=uxDFlPGRLX
- Pagina de demo de FlowDec: https://sp-uhh.github.io/FlowDec/
- Checkpoints (GitHub Releases): https://github.com/facebookresearch/FlowDec/releases/download/checkpoints/checkpoints.zip
- Repositorio GitHub de FlowDec: https://github.com/facebookresearch/FlowDec
- Licencia CC BY-NC 4.0: http://creativecommons.org/licenses/by-nc/4.0/
- Dependencia conditional-flow-matching: https://github.com/atong01/conditional-flow-matching
- Dependencia sgmse: https://github.com/sp-uhh/sgmse
- Dependencia audiotools: https://github.com/descriptinc/audiotools
- Dependencia descript-audio-codec: https://github.com/descriptinc/descript-audio-codec
