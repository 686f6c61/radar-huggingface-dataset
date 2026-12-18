# shun1968/roller-kiln-world-model

## Resumen

El modelo `roller-kiln-world-model` es un world model fisicamente informado desarrollado por el usuario shun1968 para la prediccion de temperaturas de gas en hornos de rodillos industriales (roller kilns) en un contexto de control predictivo por modelo (MPC). Se trata de un snapshot de investigacion acompanado del paper arXiv:2612.21472, disenado para planificacion en lazo cerrado y diagnostico, no como controlador desplegable en planta real.

Arquitectonicamente es un Transformer espaciotemporal de 4 capas con 617.417 parametros entrenables, que procesa 20 zonas termicas y un horizonte de prediccion de 800 segundos. Incorpora un sesgo de atencion basado en topologia fisica de transporte (acoplamiento termico adyacente, adveccion de material aguas abajo y flujo de gases en contracorriente), junto con un esquema de incertidumbre multi-cabeza con tres semillas independientes.

Su relevancia radica en que proporciona un checkpoint reproducible, interfaces limpias y scripts de referencia para que investigadores contribuyan datos reales de hornos y realicen estudios de adaptacion de dominio o ajuste fino, con una licencia Apache-2.0 permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer espaciotemporal de 4 capas con sesgo de atencion fisico (physics transport topology attention bias) |
| Parametros totales | 617.417 entrenables (state_dict: ~1.027.085 elementos tensoriales incluyendo buffers) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | L_hist = 10 slices historicos + L_fut = 22 slices futuros; 20 tokens de zona espacial; horizonte temporal de 800 s (dt = 10 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de series temporales, no linguistico) |
| Licencia | Apache-2.0 (codigo, pesos y gemelo fisico); datos contribuidos CC-BY-4.0 |
| Formato de pesos | PyTorch checkpoint (`ckpt_v13_steady.pt.phase1.pt`, ~4,14 MB) |

## Arquitectura y entrenamiento

El modelo `PhysicsAwareWorldModel` es un Transformer espaciotemporal de 4 capas con `d_model = 128` y 8 cabezas de atencion. Procesa una rejilla temporal multiescala: 10 pasos finos a `dt = 10 s` seguidos de una agregacion en bins gruesos de 60 s (`coarse_bin = 6`), lo que produce 22 bins de prediccion sobre un horizonte de 800 segundos. La innovacion principal es un sesgo de atencion `B_phys` que codifica la topologia fisica del horno: acoplamiento termico entre zonas adyacentes, adveccion del material aguas abajo y flujo de gases en contracorriente. Ademas, emplea tres cabezas de prediccion con semillas independientes (17, 101, 20260707) que predicen incrementos de temperatura y log-varianza por bin, integrados mediante un kernel exponencial leaky con constante de tiempo aprendible, combinando incertidumbre epistemica y aleatoria.

El entrenamiento se realiza sobre trayectorias generadas por un gemelo fisico de primeros principios (`RollerKilnSimulator`), no sobre datos reales de planta DCS. Se incluyen pares de bifurcacion contrafactual con ruido OU de valor calorifico congelado, relajacion a equilibrio termico en lazo abierto (`u0 = 0.3`) antes de la excitacion, y un esquema de entrenamiento en dos etapas. Las entradas (`hist_obs`) tienen `obs_dim = 5`: temperatura de gas del horno, temperatura superficial y de nucleo del material (via soft sensor), accion de calentamiento por zona y offset global de velocidad de rodillos. La salida principal es la trayectoria de temperatura de gas por zona con su varianza predictiva total.

## Capacidades

- Prediccion de trayectorias de temperatura de gas en 20 zonas de un horno de rodillos con horizonte de 800 segundos.
- Estimacion de incertidumbre predictiva descompuesta en componentes epistemica y aleatoria.
- Soporte de planificacion en lazo cerrado mediante control MPPI agrupado (grouped MPPI) y funcion de coste de calidad (`QualityCost`).
- Integracion con sensores blandos (`MaterialThermalEstimator`) para estimar temperaturas superficial y de nucleo del material.
- Modelado de la relacion de velocidad de rodillos (`v = v_base * (1 + 0.3 * dv)`) y su efecto sobre el proceso.
- Capacidad de adaptacion de dominio y ajuste fino con datos reales de horno mediante `finetune_real.py`.
- Ajuste offline de parametros de control MPC mediante `tune_mpc_offline.py`.
- No dispone de capacidades linguisticas, de generacion de texto, codigo, vision ni tool calling.

## Casos de uso

- Investigacion en control predictivo de hornos industriales: el modelo sirve como gemelo predictivo para explorar estrategias MPPI en simulacion antes de validar en planta, gracias a su horizonte de 800 s y su modelado explicito de la dinamica termica entre zonas.
- Adaptacion de dominio con datos reales: investigadores pueden recopilar datos de DCS de hornos reales conforme a `DATA_SPEC.md`, ejecutar `validate_data.py` y realizar ajuste fino con `finetune_real.py` para evaluar la transferencia del gemelo fisico a condiciones reales.
- Diagnostico de calidad de producto: el modelo predice temperaturas de gas que alimentan la funcion `QualityCost` para evaluar si una trayectoria de control mantiene el material dentro de la ventana de temperatura de coccion.
- Estudio de incertidumbre en procesos termicos: las tres cabezas con semillas independientes y la descomposicion epistemica/aleatoria permiten analizar donde el modelo es menos fiable, util para disenar politicas de control robustas.
- Generacion de datos sinteticos contrafactuales: los pares de bifurcacion con ruido OU congelado permiten estudiar respuestas del horno a perturbaciones controladas sin riesgo en planta.
- Docencia y formacion en control de procesos: el repositorio incluye interfaces limpias, scripts de referencia y un Space interactivo (`roller-kiln-world-model-studio`) para experimentar con el modelo sin infraestructura industrial.
- Benchmarking de metodos de world models fisicamente informados: el checkpoint reproducible y el paper asociado permiten comparar enfoques de sesgo fisico en atencion y esquemas de incertidumbre multi-cabeza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. El checkpoint ocupa ~4,14 MB y el modelo tiene 617.417 parametros entrenables, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100, H100 ni RTX 4090. Una GTX 1650 o integrada moderna es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: PyTorch nativo (el modelo se carga directamente con `torch.load`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de world models para hornos de rodillos con las mismas caracteristicas.

## Limitaciones y advertencias

- El checkpoint es un snapshot de investigacion entrenado exclusivamente sobre un gemelo fisico, no sobre datos reales de planta DCS; su transferencia a hornos reales no esta validada.
- Prohibido conectar el checkpoint o cualquier planificador del repositorio (MPPI, `QualityCost`) directamente a actuadores de un horno industrial real.
- El modelo predice temperaturas de gas del horno, no directamente la ventana de evaluacion de temperatura de nucleo del producto; las metricas de calidad se evaluan por separado en el gemelo fisico.
- No es un controlador desplegable ni un producto de autoajuste de parametros de produccion.
- La licencia Apache-2.0 permite uso comercial del codigo y pesos, pero los datos contribuidos estan bajo CC-BY-4.0, lo que exige atribucion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni cuantizacion.
- La incertidumbre predictiva esta calibrada sobre el gemelo fisico; su calibracion en datos reales requerira reentrenamiento o ajuste.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shun1968/roller-kiln-world-model
- Paper arXiv: https://arxiv.org/abs/2612.21472
- Dataset companion: https://huggingface.co/datasets/shun1968/roller-kiln-operating-data
- Space interactivo: https://huggingface.co/spaces/shun1968/roller-kiln-world-model-studio
