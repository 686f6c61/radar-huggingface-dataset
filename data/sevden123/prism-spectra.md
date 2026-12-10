# sevden123/prism-spectra

## Resumen

PRISM-Spectra es un modelo ONNX de regresión espectral que estima la distribución de potencia espectral (SPD) en 401 bandas (380-780 nm, paso de 1 nm) a partir de cinco valores de entrada: los componentes normalizados R, G y B de un píxel y sus coordenadas cromáticas x, y. Lo desarrolla el usuario sevden123 y se publica bajo licencia MIT. El modelo resuelve un problema muy concreto: obtener una aproximación de la SPD de una fuente de luz a partir de una representación RGB+xy, algo que normalmente requiere espectrorradiómetros físicos, y derivar de ella métricas de carga circadiana según CIE S 026 (EDI melanópico, lux fotópico, ratio mp, estímulo circadiano CS, supresión de melatonina y desplazamiento de fase).

El modelo es extremadamente ligero (el repositorio ocupa 0,0 GB y se distribuye como un único `model.onnx` sin dependencias `.data`), con una latencia declarada de 0,35 ms y un r2_score de 0,954 según la model card. Está pensado para ejecutarse en tiempo real, incluso en navegador mediante `onnxruntime-web` con CORS abierto, lo que lo hace adecuado para aplicaciones interactivas de iluminación, visualización o monitorización circadiana.

No es un modelo de lenguaje ni un transformer generativo: es un regresor numérico especializado. La información disponible sobre arquitectura interna, datos de entrenamiento y composición del dataset es muy limitada, por lo que varias especificaciones se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de regresión empaquetada en ONNX (detalle interno no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 5 valores por muestra) |
| Tipos de cuantizacion | no disponible (se distribuye un único `model.onnx` en float32 según el contrato de entrada) |
| Idiomas soportados | no aplica (modelo numérico, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx` o `prism.onnx`), sin ficheros `.data` externos; incluye `cie_curves.json` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red. El contrato del modelo especifica una entrada `input_rgb_xy` de tipo `float32` con forma `[batch_size, 5]`, correspondiente a `[R/255, G/255, B/255, x, y]`, y una salida `output_spd_log` de tipo `float32` con forma `[batch_size, 401]`, que representa `log(SPD + 1e-4)` para las longitudes de onda de 380 a 780 nm en pasos de 1 nm. Se trata, por tanto, de un regresor que mapea una representación cromática compacta a un espectro completo en escala logarítmica, lo que estabiliza la predicción de bandas de baja energía.

El repositorio incluye `cie_curves.json` con las curvas `v_lambda` (eficiencia luminosa fotópica), `s_mel_curve` (curva de sensibilidad melanópica) y `melanopic_edi_weights`, que se usan para derivar las métricas fotométricas y circadianas a partir de la SPD estimada. No se especifican en la información disponible el número de tokens, la composición del dataset de entrenamiento, ni si se aplicaron técnicas de RLHF/DPO (no aplicables a este tipo de modelo). Tampoco se documentan innovaciones como decodificación especulativa o atención lineal, al no ser un modelo generativo.

## Capacidades

- Estimación de la distribución de potencia espectral (SPD) en 401 bandas de 380 a 780 nm a partir de entradas RGB+xy.
- Cálculo de métricas fotópicas: lux fotópico (referencia de 52,11 lux en el test de entrada).
- Cálculo de métricas circadianas según CIE S 026: EDI melanópico (0,87 en la referencia), ratio mp (0,0168), estímulo circadiano CS (0,0015), supresión de melatonina (1,23 %) y desplazamiento de fase (0,323 h).
- Clasificación de nivel de riesgo circadiano (en la referencia: "GÜVENLİ (Düşük)", es decir, seguro/bajo).
- Detección de pico de longitud de onda (444,0 nm en la referencia) y escala angular (0,9659).
- Ejecución en tiempo real con latencia declarada de 0,35 ms.
- Ejecución en navegador mediante `onnxruntime-web` desde URL con CORS abierto.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Diseño de iluminación circadiana: dado el color de una fuente (RGB+xy), el modelo estima su SPD y las métricas EDI, CS y supresión de melatonina para evaluar si una luminaria es adecuada para espacios de trabajo diurnos o para entornos nocturnos de bajo impacto circadiano.
- Monitorización en tiempo real de pantallas: integrado en un pipeline de captura de píxeles, permite calcular en 0,35 ms por muestra la carga melanópica de un display y ajustar el balance de color dinámicamente.
- Aplicaciones web interactivas: al ejecutarse con `onnxruntime-web` desde una URL con CORS abierto, puede desplegarse en el navegador sin backend para visualizar espectros y métricas circadianas a partir de una imagen o un selector de color.
- Investigación en cronobiología: permite generar estimaciones rápidas de SPD y métricas CIE S 026 para grandes volúmenes de muestras de color sin necesidad de espectrorradiómetro, como paso previo o complementario a mediciones físicas.
- Fotografía y postproducción: estimación de la SPD de fuentes de luz en una escena a partir de valores RGB+xy para corrección de color o simulación de condiciones lumínicas.
- Sistemas de alerta de higiene del sueño: integrado en una app de bienestar, el modelo puede clasificar el riesgo circadiano de la iluminación ambiental (nivel de riesgo incluido en la salida) y recomendar ajustes.
- Automatización de edificios (smart lighting): uso del modelo como componente de control que adapta la temperatura de color y la intensidad según la carga melanópica estimada.

## Benchmarks y rendimiento

La model card reporta las siguientes métricas de rendimiento y resultados del test de entrada de referencia. No se dispone de comparaciones con otros modelos.

| Metrica | Valor |
|---|---|
| r2_score | 0,954 |
| latency_ms | 0,35 |
| bands | 401 |

Resultados del test de entrada de referencia:

| Salida | Valor |
|---|---|
| peak_wavelength_nm | 444,0 |
| angular_scale | 0,9659 |
| g_t | 0,6689 |
| photopic_lux | 52,11 |
| melanopic_edi | 0,87 |
| mp_ratio | 0,0168 |
| circadian_stimulus_cs | 0,0015 |
| melatonin_suppression_pct | 1,23 |
| phase_shift_hours | 0,323 |
| risk_level | GÜVENLİ (Düşük) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: muy baja; el repositorio ocupa 0,0 GB y el modelo se distribuye como un único fichero ONNX, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; cualquier GPU moderna (RTX 4090, A100, H100) ejecutará la inferencia con latencia despreciable. En CPU, la latencia declarada de 0,35 ms sugiere que es viable en tiempo real.
- Cabe en GPU consumer: sí, en cualquier modelo (incluso integradas) y en CPU.
- Opciones de despliegue: `onnxruntime` (Python), `onnxruntime-web` (navegador), y cualquier runtime compatible con ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: latencia declarada de 0,35 ms por inferencia; el throughput no se especifica, pero al ser un modelo de tamaño mínimo y soportar batch, se espera un throughput alto en GPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de estimación espectral RGB a SPD en la documentación proporcionada. Se indica "no disponible".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PRISM-Spectra | no disponible | no aplica (entrada fija de 5 valores) | r2_score 0,954; latencia 0,35 ms | MIT | Hugging Face (ONNX) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La información sobre arquitectura interna, datos de entrenamiento y proceso de validación es muy escasa; no es posible evaluar la robustez fuera de la distribución de entrenamiento.
- El modelo estima la SPD a partir de RGB+xy, una representación de muy baja dimensionalidad; la reconstrucción es una aproximación y puede fallar en fuentes de luz con espectros no representables por ese espacio cromático (por ejemplo, LED con picos estrechos o luces con alto contenido en UV/IR fuera del rango 380-780 nm).
- El r2_score de 0,954 se declara sin detallar el conjunto de validación ni la métrica por banda; el error puede concentrarse en bandas de baja energía.
- Las métricas circadianas derivadas (EDI, CS, supresión de melatonina) dependen de las curvas CIE incluidas en `cie_curves.json`; su validez está acotada a la implementación de CIE S 026 que se haya usado.
- El nivel de riesgo se reporta en turco ("GÜVENLİ (Düşük)"); no se documenta una API de localización.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües.
- Licencia MIT: permite uso comercial y modificación, pero no se ofrece garantía alguna ni se documentan sesgos; al ser un modelo numérico, el riesgo de sesgo se refiere a la cobertura del espacio cromático de entrenamiento, no a sesgos sociales.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de extrapolación incorrecta fuera del rango de colores visto en entrenamiento.
- El número de descargas (14) y de likes (0) es muy bajo, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sevden123/prism-spectra
- Fichero ONNX (acceso directo): https://huggingface.co/sevden123/prism-spectra/resolve/main/model.onnx
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
