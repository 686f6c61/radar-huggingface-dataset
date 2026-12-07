# shun1968/roller-kiln-world-model

## Resumen

Roller Kiln Physics-Aware World Model es un modelo de mundo (world model) para el control predictivo de hornos de rodillos industriales, desarrollado por el usuario shun1968 y publicado como snapshot de investigación. Su tarea principal es la previsión de la temperatura del gas de horno en las 20 zonas espaciales de un horno de rodillos, con un horizonte de 800 segundos (unos 13,3 minutos) y un paso temporal de 10 segundos. El modelo predice trayectorias de temperatura condicionadas a acciones de control (potencia de quemadores por zona y velocidad global de rodillos), lo que permite planificación en bucle cerrado y estudios de diagnóstico.

El checkpoint público es un transformer espaciotemporal de 4 capas con 617.417 parámetros entrenables (unos 4,14 MB), muy compacto y diseñado para ser reproducible. La innovación principal es la incorporación de un sesgo de atención basado en la topología física de transporte del horno (acoplamiento térmico entre zonas adyacentes, advección del material aguas abajo y flujo de gases en contracorriente), junto con tres cabezas de predicción independientes que modelan incertidumbre epistémica y aleatoria.

Es relevante porque ofrece una interfaz limpia y una especificación estricta de datos para que investigadores e ingenieros puedan contribuir datos reales de hornos y realizar estudios de adaptación de dominio. El autor advierte explícitamente de que no es un controlador validado en planta ni debe conectarse directamente a actuadores reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer espaciotemporal de 4 capas con sesgo de atención de topología física (PhysicsAwareWorldModel) |
| Parametros totales | 617.417 parámetros entrenables; el state_dict incluye además 409.668 elementos de buffer (~1.027.085 elementos tensoriales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 10 rebanadas temporales históricas (L_hist = 10) + 22 rebanadas futuras de consulta (L_fut = 22); horizonte de 800 s con dt = 10 s |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache-2.0 (código, pesos y gemelo físico); datos contribuidos bajo CC-BY-4.0 |
| Formato de pesos | PyTorch (.pt); checkpoint principal ckpt_v13_steady.pt.phase1.pt de ~4,14 MB |

## Arquitectura y entrenamiento

El modelo procesa tokens espaciotemporales: 10 rebanadas históricas más 22 rebanadas futuras de consulta, cada una con 20 tokens de zona espacial. El backbone es un transformer de 4 capas con d_model = 128 y 8 cabezas de atención, al que se añade un sesgo de atención de transporte físico (B_phys) que codifica el acoplamiento térmico entre zonas adyacentes, la advección del material aguas abajo y el flujo de gases en contracorriente. La rejilla temporal es multiescala: 10 pasos finos de 10 s seguidos de agregación media en bins de 60 s (coarse_bin = 6), lo que produce las 22 rebanadas futuras. La entrada tiene obs_dim = 5 (temperatura del gas, temperatura superficial y de núcleo del material estimadas por un soft sensor, acción de calentamiento por zona y desplazamiento global de velocidad de rodillos), normalizadas con centro de 1000 K y escala de 500 K.

El entrenamiento se realiza sobre un gemelo físico de primeros principios (RollerKilnSimulator), no sobre registros reales de DCS de planta. Se generan trayectorias de unas 2.500 pasos con pares contrafactuales de horquillas de acción (±δ desde instantáneas idénticas con ruido OU de poder calorífico congelado) y una relajación de equilibrio térmico en bucle abierto (u0 = 0,3) antes de la excitación. El entrenamiento es en dos etapas: el 60% inicial con MSE multi-cabeza (bootstrap) y el 40% final con NLL para calibrar la varianza. El checkpoint phase1 se guarda al final de la primera etapa para evitar la deriva del nivel medio de la segunda. La incertidumbre se modela con tres cabezas de predicción con semillas independientes (17, 101, 20260707), cada una prediciendo incrementos de temperatura y log-varianza por bin, integrados mediante un kernel exponencial con fuga de tiempo continuo y constante de tiempo τ aprendible; la incertidumbre total combina componentes epistémica y aleatoria.

## Capacidades

- Previsión de temperatura de gas de horno por zona: genera trayectorias de temperatura para 20 zonas espaciales con horizonte de 800 s y paso de 10 s.
- Predicción condicionada a acciones de control: acepta comandos de potencia por zona (20) y un desplazamiento global de velocidad de rodillos como entrada futura.
- Estimación de incertidumbre: devuelve varianza predictiva total (epistémica más aleatoria) y diagnósticos por cabeza (head_means, head_logvars, head_varcum, epistemic, aleatoric).
- Anclaje residual: las predicciones se anclan a la última temperatura de gas histórica, lo que estabiliza la trayectoria.
- Soporte de planificación en bucle cerrado: pensado para MPC (model-predictive-control) y MPPI en entornos offline.
- Modelado de dinámica física: incorpora relaciones de velocidad de rodillos (v = v_base · (1 + 0,3 · dv) con v_base = 0,02 m/s) y topología de transporte térmico.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües: es un modelo numérico de series temporales, no un modelo de lenguaje.

## Casos de uso

- Investigación en control predictivo de hornos: el modelo se integra en un bucle MPC offline (tune_mpc_offline.py) para explorar parámetros de control bajo protocolos explícitos, aprovechando su capacidad de predecir trayectorias de temperatura condicionadas a acciones.
- Estudio de adaptación de dominio: investigadores pueden contribuir datos reales de hornos que cumplan DATA_SPEC.md y ejecutar finetune_real.py para estudiar la transferencia del gemelo físico a planta real.
- Diagnóstico de dinámica térmica: el sesgo de atención físico permite analizar cómo se propaga el calor entre zonas adyacentes y cómo afecta la velocidad de rodillos, útil para identificar cuellos de botella térmicos.
- Validación de datos operativos: validate_data.py permite verificar que los registros de planta cumplen el esquema antes de usarlos en entrenamiento o evaluación.
- Docencia y reproducibilidad: al ser un checkpoint compacto (4,14 MB) con interfaces limpias y un gemelo físico, sirve para enseñar modelado de mundo y control en entornos simulados sin riesgo industrial.
- Exploración de incertidumbre en series temporales: las tres cabezas con semillas independientes y el kernel exponencial permiten estudiar calibración de varianza y cuantificación de incertidumbre en predicción de series temporales industriales.
- Demostración interactiva: el Space roller-kiln-world-model-studio permite visualizar predicciones y explorar el comportamiento del modelo sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa ~4,14 MB y el modelo tiene 617.417 parámetros entrenables, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; una RTX 3060, RTX 4090 o incluso una GPU integrada son suficientes. Para entrenamiento o fine-tuning, una RTX 3090 o A100 acelera las iteraciones, aunque el tamaño no lo exige.
- Cabe en consumer GPU: sí, en cualquier GPU consumer moderna e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo (carga directa del checkpoint .pt); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones. Dado el tamaño reducido, se espera latencia de milisegundos por lote en GPU, pero no se confirma en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de mundo para hornos de rodillos con características equivalentes (physics-informed, 20 zonas, horizonte de 800 s, licencia Apache-2.0).

## Limitaciones y advertencias

- Entrenado exclusivamente sobre un gemelo físico simulado (RollerKilnSimulator), no sobre registros reales de DCS de planta; el rendimiento en planta real no está validado.
- Prohibido conectar el checkpoint o cualquier planificador del repositorio (MPPI, QualityCost) directamente a actuadores de un horno industrial real.
- No es un controlador desplegable validado en planta ni un producto de ajuste automático de parámetros de producción.
- El modelo predice temperatura de gas de horno por zona, no la ventana de evaluación de temperatura de núcleo del producto; las métricas de calidad se evalúan por separado en el gemelo físico.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero existe riesgo de predicciones no calibradas fuera de la distribución de entrenamiento del simulador.
- Sesgos conocidos: no documentados; al entrenar solo con el gemelo físico, puede heredar las simplificaciones del simulador.
- Limitaciones de contexto: ventana histórica fija de 10 rebanadas y horizonte fijo de 22 rebanadas futuras; no admite longitudes variables sin reentrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial del código, pesos y gemelo físico; los datos contribuidos quedan bajo CC-BY-4.0, lo que exige atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es 0.0 GB, lo que sugiere que los artefactos podrían no estar completamente subidos o que la métrica no refleja el contenido real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shun1968/roller-kiln-world-model
- Dataset complementario: https://huggingface.co/datasets/shun1968/roller-kiln-operating-data
- Space interactivo: https://huggingface.co/spaces/shun1968/roller-kiln-world-model-studio
