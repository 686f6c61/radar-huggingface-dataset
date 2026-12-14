# yhz-linearalgebra/TKCAM

## Resumen

TKCAM (Text and Keyframe to Camera Trajectory Generation) es un modelo de generacion de trayectorias de camara a partir de descripciones de texto, presentado en NeurIPS 2026 por Haozhe Yang, Zhiyang Dou, Zekai Gu, Cheng Lin, Wenping Wang, Yuan Liu y Taku Komura. El modelo produce una secuencia de poses de camara (matriz de rotacion en representacion 6D mas traslacion) coherente con una instruccion textual, y de forma opcional con el primer fotograma de la escena o con hasta cuatro fotogramas clave situados en instantes concretos. No es un modelo de lenguaje ni un generador de video: es un modelo de control de trayectoria pensado para integrarse en pipelines de sintesis de video o de navegacion virtual.

La arquitectura sigue la receta MoMask de tres etapas: un VQ-VAE residual que tokeniza las trayectorias, un transformer enmascarado que genera los tokens de forma discreta y un transformer residual que refina la prediccion. El texto se codifica con un `t5-base` congelado y las imagenes con un CLIP ViT-B/32 congelado. El repositorio de Hugging Face contiene unicamente los checkpoints (unos 0,3 GB), no los pesos de los codificadores, que se descargan de sus repositorios publicos.

Su relevancia actual radica en que aborda un problema poco cubierto: la mayoria de modelos texto-a-video no ofrecen control explicito ni interpretable de la camara. TKCAM separa la trayectoria del contenido visual y permite condicionarla con texto e imagenes clave, lo que facilita su uso en produccion audiovisual, simulacion y generacion de datos sinteticos. La licencia MIT y la disponibilidad del dataset RealEstate10K-Cap y del codigo lo hacen directamente reutilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoMask de tres etapas: VQ-VAE residual + transformer enmascarado + transformer residual |
| Parametros totales | no disponible (el `MANIFEST.json` del repo incluye recuentos por checkpoint, no agregados en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; ventana del VQ-VAE de 128 tokens y duraciones de 3 a 11 s a 30 fps |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el texto se procesa con `t5-base`, multilingue en origen, pero no se documenta cobertura por idioma) |
| Licencia | MIT |
| Formato de pesos | `.tar` de PyTorch (`state_dict`); trayectorias de salida en `.npy` (`(T, 9)` y `(T, 4, 4)`) |

## Arquitectura y entrenamiento

El modelo reutiliza el pipeline MoMask en tres fases. Primero, un VQ-VAE residual (`rvq_w128_nq4_cb256_25kfixed_60ep`, con 4 cuantizadores, 256 codigos por libro y ventana de 128) comprime la trayectoria en una secuencia de tokens discretos. Despues, un transformer enmascarado genera los tokens de forma iterativa y un transformer residual refina los tokens predichos. El texto se codifica con `t5-base` congelado y las imagenes con `openai/clip-vit-base-patch32` congelado; ninguno de los dos se incluye en el repositorio.

Se liberan seis checkpoints de transformer (tres modos por dos etapas), seleccionados por FID de validacion con un evaluador CLaTr: `noframe` (solo texto), `firstframe` (texto mas primer fotograma) y `xframe` (texto mas hasta cuatro fotogramas clave en instantes elegidos). El entrenamiento usa el split `train` de RealEstate10K-Cap (21.250 clips), 600 epocas por transformer, tasa de aprendizaje 5e-5 y condicionamiento visual con el primer fotograma o con entre 0 y 4 fotogramas clave muestreados aleatoriamente. Las trayectorias son camera-to-world relativas al primer fotograma, con ejes OpenGL (+X derecha, +Y arriba, -Z adelante) y 30 fps.

## Capacidades

- Generacion de trayectorias de camara a partir de descripciones textuales en lenguaje natural.
- Condicionamiento por primer fotograma para fijar el punto de partida de la trayectoria.
- Condicionamiento por hasta cuatro fotogramas clave situados en instantes concretos (formato `imagen@segundos`).
- Salida en multiples formatos: rotacion 6D mas traslacion `(T, 9)`, matrices camera-to-world `(T, 4, 4)`, animacion MP4 y metadatos JSON.
- Duraciones configurables entre 3 y 11 segundos (el entrenamiento cubre aproximadamente 4,0 a 9,3 s).
- Inferencia por lotes a partir de un fichero de prompts, segun el repositorio de codigo.
- No soporta tool calling, agentes, vision general ni audio: la tarea es exclusivamente la generacion de trayectorias.

## Casos de uso

- Previsualizacion de movimiento de camara en produccion audiovisual: dado un guion de movimiento ("la camara avanza lentamente y revela el salon"), el modelo devuelve una trayectoria en formato `.npy` que puede importarse en Blender o Unreal para animar una camara virtual antes de rodar.
- Control de camara en pipelines de texto-a-video: la trayectoria generada se usa como condicionamiento geometrico de un modelo de video, separando el movimiento de camara del contenido, algo que los modelos texto-a-video habituales no permiten controlar de forma explicita.
- Navegacion en recorridos inmobiliarios: con `firstframe` o `xframe`, el modelo genera el recorrido de una camara por una vivienda a partir de fotogramas clave de distintas estancias, util para tours virtuales generados automaticamente.
- Generacion de datos sinteticos para entrenamiento: el modo por lotes permite producir miles de trayectorias etiquetadas con texto para entrenar modelos de estimacion de pose o de control de camara.
- Simulacion y robotica: las trayectorias camera-to-world en ejes OpenGL pueden alimentar simuladores para definir vistas de camara en escenarios sinteticos o para planificar movimientos de un cabezal de captura.
- Edicion y postproduccion: dado un clip existente, se puede generar una trayectoria alternativa coherente con una nueva descripcion textual y usarla como referencia para estabilizacion, retargeting o generacion de planos adicionales.
- Prototipado rapido de storyboards: con duraciones de 3 a 11 s y salida MP4, un equipo puede iterar sobre movimientos de camara sin necesidad de renderizar la escena completa.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de validacion (2.500 clips) con evaluador CLaTr. R@k es recuperacion texto-a-trayectoria sobre todo el split, en porcentaje:

| Modo | FID (menor es mejor) | R@1 | R@3 | R@10 | Matching |
|---|---|---|---|---|---|
| `noframe` | 0,042 | 2,1 | 5,2 | 13,5 | 0,289 |
| `firstframe` | 0,045 | 2,5 | 5,6 | 13,6 | 0,279 |
| `xframe` | 0,045 | 2,6 | 5,7 | 14,7 | 0,288 |

No se han publicado en la informacion disponible comparaciones con otros modelos de generacion de trayectorias de camara.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio completo ocupa 0,3 GB, por lo que los checkpoints caben holgadamente en cualquier GPU consumer; el consumo dominante procedera de los codificadores `t5-base` y CLIP ViT-B/32 y del proceso de generacion iterativa.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM deberia ser suficiente para inferencia en precision completa; no se documentan requisitos minimos oficiales.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060 y superiores, dado el tamano reducido de los pesos.
- Opciones de despliegue: scripts de Python del repositorio oficial (`scripts/generate.py`) sobre PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de generacion de trayectorias de camara condicionada por texto con los que establecer una comparacion cuantitativa. Como referencia cualitativa, TKCAM se apoya en MoMask (MIT, generacion de movimiento humano) y emplea codificadores publicos (`t5-base`, CLIP ViT-B/32); no se han encontrado en la informacion disponible alternativas directas con parametros, contexto y benchmarks comparables.

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TKCAM | no disponible | ventana VQ-VAE de 128 tokens | FID 0,042-0,045 en validacion | MIT | Hugging Face y GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo genera trayectorias, no imagenes ni video: no sustituye a un modelo texto-a-video, sino que lo complementa.
- Las duraciones se recortan al rango de 3 a 11 s; el entrenamiento cubre aproximadamente 4,0 a 9,3 s, por lo que los extremos del rango pueden degradar la calidad.
- La recuperacion texto-a-trayectoria es baja (R@1 entre 2,1 y 2,6 %), lo que indica que la alineacion fina entre texto y trayectoria es limitada y que distintas descripciones pueden producir movimientos parecidos.
- El condicionamiento visual depende de CLIP ViT-B/32, con resolucion y capacidad limitadas; escenas con geometria compleja pueden no quedar bien reflejadas.
- No se documentan sesgos especificos, pero el entrenamiento sobre RealEstate10K-Cap (clips inmobiliarios) puede sesgar los movimientos hacia patrones de recorrido de interiores.
- Riesgo de alucinacion geometrica: la trayectoria puede atravesar obstaculos o producir movimientos fisicamente implausibles al no modelar la escena 3D.
- Cobertura idiomatica no documentada; el uso de `t5-base` sugiere capacidad multilingue, pero no hay evaluacion por idioma.
- Licencia MIT permite uso comercial, pero los codificadores T5 y CLIP se descargan por separado y quedan sujetos a sus propias licencias.
- El proyecto es muy reciente y con pocas descargas (0 en el momento de la consulta); la madurez y el soporte de la comunidad son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/yhz-linearalgebra/TKCAM
- Paper (arXiv): https://arxiv.org/abs/2610.11105
- Codigo: https://github.com/linearalgebrayhz/TKCAM
- Pagina del proyecto: https://linearalgebrayhz.github.io/projects/TKCAM/
- Dataset RealEstate10K-Cap: https://huggingface.co/datasets/yhz-linearalgebra/RealEstate10K-Cap
- MoMask (base arquitectonica): https://github.com/EricGuo5513/momask-codes
- Codificador de texto `t5-base`: https://huggingface.co/t5-base
- Codificador visual CLIP ViT-B/32: https://huggingface.co/openai/clip-vit-base-patch32
