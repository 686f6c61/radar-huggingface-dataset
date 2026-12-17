# smileyenot983/robust3r

## Resumen

Robust3R es un modelo recurrente de reconstruccion 3D feed-forward y causal desarrollado por Ramil Khafizov, Artem Komarichev, Ruslan Rakhimov, Matvey Zaitsev, Peter Wonka y Evgeny Burnaev, presentado en AAAI 2027. Resuelve un problema concreto: reconstruir geometria 3D a partir de secuencias multimodales en las que las entradas pueden ser incompletas o poco fiables, aceptando RGB con profundidad, pose de camara y calibracion como priors independientemente opcionales.

El modelo se apoya en un encoder de profundidad dedicado que aporta observaciones cuando falta RGB, y en un mecanismo de feedback intercalado que refina los priors geometricos usando las observaciones y un estado persistente de la escena. Su relevancia actual radica en que la mayoria de los sistemas de reconstruccion 3D asumen entradas limpias y completas, mientras que en escenarios reales (caidas de camara, sensores degradados, calibracion imprecisa) esa suposicion no se cumple.

El checkpoint publicado es un modelo de 512 pixeles (`checkpoint_v64_bcore1.pth`), derivado de CUT3R y construido sobre DUSt3R y CroCo. El repositorio ocupa 15,5 GB y se distribuye bajo licencia CC BY-NC-SA 4.0, lo que restringe su uso a investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente feed-forward para reconstruccion 3D causal (basada en CUT3R/DUSt3R/CroCo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa secuencias de imagenes; el ejemplo usa `--prefix-lengths 4`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no de lenguaje) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | PyTorch (`.pth`), checkpoint `checkpoint_v64_bcore1.pth` |

## Arquitectura y entrenamiento

Robust3R es un modelo recurrente feed-forward que realiza reconstruccion 3D causal sobre secuencias multimodales. Acepta RGB junto con profundidad, pose de camara y calibracion como entradas independientemente opcionales. Un encoder de profundidad dedicado proporciona observaciones cuando RGB no esta disponible, y un mecanismo de feedback intercalado refina los priors geometricos combinando las observaciones con un estado persistente de la escena. La resolucion de entrada del checkpoint publicado es de 512 pixeles.

El checkpoint se inicializa en el update de entrenamiento de CUT3R (`cut3r`), mientras que la inferencia por defecto usa Image AFG + TTT3R (`state_afg_img_ttt3r`). La model card advierte explicitamente de que la linea de entrenamiento exacta de este checkpoint no se ha recuperado por completo y que el codigo no garantiza la reproduccion exacta del modelo publicado a partir de esas configuraciones. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, al tratarse de un modelo de vision y no de lenguaje. El codigo conserva los nombres internos `Blind3r` y `ARCroco3DStereoConfig` por compatibilidad con el checkpoint. El checkpoint no contiene estado de optimizador ni scaler, por lo que sirve para inicializar inferencia o un nuevo ajuste fino, no para reanudar entrenamiento.

## Capacidades

- Reconstruccion 3D causal y feed-forward a partir de secuencias de imagenes.
- Estimacion de profundidad en espacio de camara (Z), con mapas de confianza por fotograma.
- Estimacion de poses camara-mundo en convencion OpenCV (X derecha, Y abajo, Z adelante).
- Aceptacion de RGB con profundidad, pose y calibracion como priors opcionales e independientes.
- Manejo de caidas de RGB: el encoder de profundidad mantiene observaciones cuando falta RGB.
- Refinamiento iterativo de priors geometricos mediante feedback intercalado y estado persistente de escena.
- Salida en mapas PLY acumulativos, metadatos y ficheros NPZ por fotograma (profundidad, confianza, poses).
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, codigo, tool calling ni agentes.

## Casos de uso

- Reconstruccion 3D en entornos con sensores degradados: el modelo acepta profundidad, pose y calibracion como priors opcionales, de modo que puede reconstruir una escena aunque parte de las vistas carezcan de RGB, como demuestra el ejemplo de caida de RGB en un despacho de ScanNet.
- Investigacion en robustez multimodal: permite estudiar experimentalmente como degradan la reconstruccion la ausencia de modalidades o la presencia de priors ruidosos, con protocolos de benchmark definidos en el paper.
- Reconstruccion de escenas a partir de video con calibracion aproximada: el ejemplo incluido de 7Scenes usa poses ground-truth, profundidad preparada y calibracion aproximada, lo que sirve como punto de partida para pipelines con calibracion imperfecta.
- Prototipado de sistemas de captura 3D con camaras RGB-D: la salida por fotograma en NPZ (profundidad, confianza, poses camara-mundo) se integra facilmente en pipelines de fusion y post-procesado.
- Evaluacion comparativa de metodos de reconstruccion feed-forward: al ser un modelo causal con estado persistente, permite medir el efecto de distintos updates de inferencia (`state_afg_img_ttt3r` frente a `cut3r`) sobre la calidad geometrica.
- Generacion de mallas PLY para visualizacion y analisis cualitativo: los mapas PLY acumulativos permiten inspeccionar la geometria reconstruida en herramientas 3D estandar.
- Linea base para ajuste fino en dominios especificos: el checkpoint esta pensado para inicializar nuevos entrenamientos, por lo que puede adaptarse a escenarios con patrones de fallo de sensores propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper (arXiv:2612.06591) para los protocolos de benchmark y resultados, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma numerica; depende de la resolucion (checkpoint de 512 pixeles), la longitud de la secuencia, la precision y la configuracion de update.
- GPU recomendadas: el entorno documentado y los ejemplos se verificaron en una NVIDIA A40.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante el script incluido `bash_scripts/inference_robust3r.sh`, con dependencias del repositorio o mediante Docker segun las instrucciones del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Robust3R | Reconstruccion 3D feed-forward recurrente multimodal | no disponible | no disponible | CC BY-NC-SA 4.0 | Hugging Face + GitHub |
| CUT3R | Reconstruccion 3D feed-forward recurrente | no disponible | no disponible | no disponible | GitHub (base de Robust3R) |
| DUSt3R | Reconstruccion 3D feed-forward por pares | no disponible | no disponible | no disponible | GitHub (base de la linea) |
| CroCo | Preentrenamiento multimodal para vision 3D | no disponible | no disponible | no disponible | GitHub (base de la linea) |

Robust3R se diferencia de CUT3R, DUSt3R y CroCo por su tratamiento explicito de entradas multimodales poco fiables: acepta priors opcionales de profundidad, pose y calibracion, y mantiene observaciones mediante un encoder de profundidad cuando falta RGB. No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigacion no comercial en reconstruccion 3D y robustez multimodal; la licencia CC BY-NC-SA 4.0 prohibe el uso comercial.
- La geometria puede ser inexacta y las puntuaciones de confianza no son probabilidades calibradas.
- Los ejemplos de caida de RGB retienen la profundidad como fuente de observacion; no implican que la reconstruccion sea posible sin observaciones informativas.
- El tiempo de ejecucion y la memoria dependen de la resolucion, la longitud de la secuencia, la precision y la configuracion de update.
- La linea de entrenamiento exacta del checkpoint no se ha recuperado por completo; el codigo no garantiza la reproduccion exacta del modelo publicado.
- Las entradas de 7Scenes incluidas usan poses ground-truth y profundidad preparada como priors limpios, ademas de calibracion aproximada, y conservan su licencia de dataset independiente.
- Las salidas son predicciones crudas del modelo, sin escala ajustada ni alineacion con ground-truth.
- El checkpoint no contiene estado de optimizador ni scaler, por lo que no permite reanudar entrenamiento.
- Deben preservarse los avisos de copyright y licencia de los proyectos upstream (CUT3R, DUSt3R, CroCo) y de los componentes y datos de terceros.
- No hay informacion sobre sesgos, alucinacion o cobertura idiomatica porque el modelo no procesa lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/smileyenot983/robust3r
- Paper (arXiv): https://huggingface.co/papers/2612.06591
- Pagina del proyecto: https://smileyenot983.github.io/robust3r/
- Codigo: https://github.com/smileyenot983/robust3r
- Checkpoint: https://huggingface.co/smileyenot983/robust3r/resolve/72dd0213f9b99e9211f5e814f63db9296f28c766/checkpoint_v64_bcore1.pth
- CUT3R: https://github.com/CUT3R/CUT3R
- DUSt3R: https://github.com/naver/dust3r
- CroCo: https://github.com/naver/croco
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
