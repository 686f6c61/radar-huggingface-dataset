# ultemica/mvc-mlx

## Resumen

`ultemica/mvc-mlx` es un repositorio de modelos base en formato `.safetensors` destinados a la aplicación MVC-MLX, una herramienta de conversión de voz en tiempo real a 48 kHz escrita íntegramente en Swift sobre `mlx-swift` para macOS con Apple Silicon. No se trata de un modelo de lenguaje, sino de un conjunto de tres componentes de un sistema de conversión de voz: un generador base VITS Flow con decodificador NSF-HiFiGAN, un codificador de contenido tipo Transformer causal y un frontend de tono y sonoridad derivado de RMVPE.

El repositorio distribuye únicamente los modelos base y de frontend bajo licencia MIT; no incluye pesos LoRA adaptados a locutores concretos. El usuario final entrena sus propias LoRA de locutor localmente en Apple Silicon dentro de la aplicación MVCStudio para macOS, lo que permite personalizar la voz sin depender de servicios en la nube.

Su relevancia radica en que ofrece un pipeline completo de conversión de voz de 48 kHz, causal y de baja latencia (con lookahead de 20 a 40 ms), ejecutable en hardware de consumo de Apple mediante MLX, con todos los componentes publicados de forma independiente y verificables por hash a través de `models.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de conversion de voz: VITS Flow + decodificador NSF-HiFiGAN ContPhase (generador), Transformer causal (codificador de contenido), frontend causal tipo RMVPE (tono y voicing) |
| Parametros totales | No disponible de forma agregada; por componente: 10,4 M (content encoder), 3,16 M (frontend de tono) y generador base de tamano no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana causal con lookahead de 20 a 40 ms segun componente |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en precision mixta (FP32 en el Flow, FP16 en el decodificador y en los modulos student) |
| Idiomas soportados | No disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | Safetensors (pre-folded para `mlx-swift`) |

## Arquitectura y entrenamiento

El repositorio agrupa tres ficheros con roles diferenciados. `mvc_v6_base_48k.safetensors` (77,0 MB) contiene el generador base a 48 kHz: un VITS Flow acoplado a un decodificador NSF-HiFiGAN ContPhase de 512 canales, con pesos en precision mixta (FP32 para el Flow y FP16 para el decodificador) y plegado previo para su carga en `mlx-swift`; deriva del modelo MIT `f0G48k`. `content_student_v3.safetensors` (36,0 MB) es un codificador de contenido Transformer causal de 10,4 M de parametros, 768 dimensiones y un lookahead de 20 a 40 ms, en FP16. `rmvpe_student.safetensors` (6,0 MB) es un frontend causal de tono y voicing de 3,16 M de parametros, con 20 ms de lookahead y representacion en 360 bins de cents, tambien en FP16.

El diseno es causal en todos los modulos, lo que habilita la inferencia en streaming con latencia acotada por el lookahead. La arquitectura sigue el esquema de VITS (Flow mas decodificador neuronal) con un frontend de extraccion de F0 y un codificador de contenido destilado, orientado a la conversion de voz manteniendo el contenido linguistico y sustituyendo la identidad del locutor. No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre el uso de tecnicas de ajuste como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Conversion de voz en tiempo real a 48 kHz con arquitectura causal y lookahead de 20 a 40 ms.
- Extraccion de tono y voicing mediante frontend causal en 360 bins de cents.
- Codificacion de contenido linguistico con un Transformer causal de 768 dimensiones.
- Entrenamiento de LoRA de locutor en local sobre Apple Silicon dentro de la aplicacion MVCStudio.
- Ejecucion nativa en macOS mediante `mlx-swift`, sin dependencias de Python en tiempo de inferencia.
- Descarga y verificacion automatica de los tres ficheros base a traves de `models.json`.
- No dispone de soporte de tool calling, agentes, vision, audio de entrada general ni capacidades multilingues de texto.

## Casos de uso

- Conversion de voz en directo para streaming y podcasting: el pipeline causal con lookahead de 20 a 40 ms permite procesar la voz del microfono en tiempo real en un Mac con Apple Silicon, sustituyendo la identidad del locutor sin salir del dispositivo.
- Creacion de personajes de voz para videojuegos y doblaje: el usuario entrena una LoRA de locutor con MVCStudio y aplica la conversion sobre grabaciones existentes a 48 kHz, manteniendo la prosodia original.
- Prototipado de voces sinteticas en investigacion de audio: los tres componentes publicados por separado (generador, codificador de contenido y frontend de tono) permiten sustituir o evaluar modulos de forma aislada sin reentrenar todo el pipeline.
- Privacidad en comunicaciones: al ejecutarse integramente en local con MLX y no requerir servicios en la nube, la conversion de voz no envia audio a terceros, lo que resulta adecuado para entornos con requisitos de confidencialidad.
- Anonimizacion de voz en grabaciones: la conversion permite transformar la voz de un hablante en una identidad sintetica antes de publicar material audiovisual, reduciendo la exposicion de la voz original.
- Educacion y accesibilidad: generacion de voces personalizadas para personas con dificultades del habla o para materiales formativos, entrenando LoRA de locutor especificas en hardware de consumo Apple.
- Integracion en aplicaciones macOS nativas: al estar los pesos en safetensors pre-folded para `mlx-swift`, un desarrollador puede incrustar el pipeline en una app Swift sin capa de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el conjunto de los tres ficheros ocupa aproximadamente 119 MB en disco (77,0 MB + 36,0 MB + 6,0 MB); en memoria, con precision mixta FP32/FP16, el consumo es del orden de cientos de megabytes, muy por debajo de 1 GB.
- GPU recomendadas: cualquier Mac con Apple Silicon (serie M) es el objetivo declarado del proyecto; no se especifican modelos concretos ni requisitos minimos de chip.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no se indica compatibilidad con GPU NVIDIA o AMD.
- Opciones de despliegue: aplicacion nativa MVCStudio para macOS (descarga desde GitHub Releases) y la libreria `mlx-swift`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se publican cifras medidas; el diseno causal con lookahead de 20 a 40 ms sugiere latencia de streaming acotada, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto o lookahead | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ultemica/mvc-mlx` | Conversion de voz 48 kHz en MLX | 10,4 M (content) + 3,16 M (frontend) + generador no especificado | 20-40 ms de lookahead causal | MIT | Hugging Face y GitHub Releases |
| RVC (Retrieval-based Voice Conversion) | Conversion de voz | No disponible | No disponible | MIT (segun proyecto original) | Repositorios publicos |
| so-vits-svc | Conversion de voz | No disponible | No disponible | AGPL-3.0 (segun proyecto original) | Repositorios publicos |
| OpenVoice | Clonacion y conversion de voz | No disponible | No disponible | MIT (segun proyecto original) | Repositorio publico |

Los datos de los modelos alternativos no proceden de la informacion proporcionada en esta ficha y deben verificarse en sus repositorios oficiales; la comparativa se ofrece solo como referencia de categoria.

## Limitaciones y advertencias

- El repositorio no incluye pesos LoRA de locutor: sin entrenar una LoRA propia, el modelo base no reproduce una identidad de voz concreta.
- El pipeline esta disenado exclusivamente para macOS con Apple Silicon y `mlx-swift`; no hay soporte declarado para Linux, Windows ni GPU NVIDIA.
- No se dispone de datos sobre sesgos, calidad subjetiva de la voz generada ni evaluaciones objetivas (MOS, similitud de locutor, inteligibilidad).
- Riesgo de uso indebido para suplantacion de identidad vocal; la licencia MIT no impone restricciones de uso etico, por lo que la responsabilidad recae en el integrador.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo deriva de `f0G48k` (MIT) y de componentes student de los que no se detalla el proceso de destilacion ni el dataset original.
- No hay informacion sobre el tratamiento de audio de entrada fuera de las condiciones previstas (48 kHz, voz), ni sobre el comportamiento ante ruido o idiomas distintos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en la misma fecha; no hay evidencia publica de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ultemica/mvc-mlx
- Repositorio GitHub del proyecto: https://github.com/tkgstrator/mvc-mlx
- Releases de MVCStudio: https://github.com/tkgstrator/mvc-mlx/releases
