# yumakemore/Padong

## Resumen

Padong es una arquitectura neuronal de secuencia en tiempo continuo, sin resolución de ecuaciones diferenciales (solver-free), disenada para series temporales irregulares y sistemas oscilatorios. La desarrollan Byunggu Yu y Justin Kim, y se distribuye como paquete de Python (`pip install padong`) con licencia MIT. Resuelve el problema de modelar trayectorias asincronas, donde los intervalos de muestreo Δt entre observaciones son arbitrarios y no uniformes, algo que las arquitecturas basadas en posiciones discretas no capturan de forma nativa.

El nucleo combina dos mecanismos: `PadongInterference`, que modela interferencia de ondas amortiguadas no local a traves de huecos temporales arbitrarios Δτᵢⱼ = τᵢ − τⱼ, y `DAWINLinear`, una integracion asociativa de ondas consecutiva con profundidad paralela O(log L) (o un escaneo asociativo O(L) en la variante `Padong-Linear`). El modelo completo es una arquitectura de secuencia con estado de ondas y amortiguadores, sin parametros totales publicados en la model card.

Su relevancia inmediata radica en que demuestra equivalencia exacta con RoPE en el limite sin friccion (Teorema 1), impone causalidad estricta con reinicio de episodios (Teorema 2) y garantiza acotacion de los estados de onda con intervalos minimos positivos (Teorema 3). En los benchmarks publicados por los autores, obtiene el menor error en prediccion de movimiento peatonal real (`ETH/UCY+JAAD`, 0.1710 ADE, con 10/10 victorias frente a 7 comparadores externos, p < 0.001) y en extrapolacion de osciladores amortiguados (`0.4028 NRMSE`), ejecutandose 2,98 veces mas rapido que `ContiFormer` con un 66,6 % menos de VRAM pico a L = 4096.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de secuencia en tiempo continuo basada en interferencia de ondas amortiguadas (`PadongInterference`) e integracion asociativa (`DAWINLinear`); solver-free, sin ODE ni SSM clasico |
| Parametros totales | No disponible (la model card no publica cifras) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como limite fijo; se reportan experimentos hasta L = 4096 con coste O(log L) en profundidad paralela y opcion O(L) de escaneo asociativo |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo numerico de series temporales); no disponible como lista de idiomas |
| Licencia | MIT |
| Formato de pesos | No se especifican pesos preentrenados; se distribuye como metodologia y libreria PyTorch (`padong` en PyPI) |

## Arquitectura y entrenamiento

Padong es una arquitectura hibrida de secuencia en tiempo continuo cuyos bloques clave son dos. Por un lado, `PadongInterference` aplica interferencia de ondas amortiguadas no local entre cualquier par de observaciones separadas por un hueco temporal arbitrario Δτᵢⱼ, permitiendo que la atencion dependa del tiempo fisico transcurrido y no de indices discretos. Por otro, `DAWINLinear` realiza una integracion asociativa de ondas consecutiva con profundidad paralela O(log L), y la variante `Padong-Linear` habilita un escaneo asociativo de campo de ondas O(L) mediante el parametro `linear_scan=True`. La model card reporta ademas una penalizacion de curvatura espacio-temporal en forma cerrada (`laplacian_penalty()`) que actua como regularizacion fisica durante el entrenamiento.

Los resultados teoricos documentados son tres: la equivalencia exacta de los logits de atencion RoPE en el limite sin friccion y sobre rejilla uniforme (Teorema 1), la imposicion de causalidad estricta con aislamiento por reinicio de episodios (mᵢ ∈ {0, 1}) (Teorema 2) y la acotacion de los estados de onda bajo un intervalo minimo positivo Δt_min (Teorema 3). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; los benchmarks se reportan con 10 semillas y 12 tareas, lo que sugiere un protocolo experimental de evaluacion reproducida mas que un modelo fundacional preentrenado.

## Capacidades

- Modelado de series temporales irregulares: acepta secuencias con intervalos fisicos arbitrarios `dt` junto a las observaciones `x`, con forma `[B, L, D]`.
- Prediccion de trayectorias de movimiento peatonal en entornos reales (`ETH/UCY+JAAD`).
- Extrapolacion de sistemas oscilatorios amortiguados fuera del rango de entrenamiento.
- Causalidad estricta en tiempo continuo y aislamiento por episodio (reset de estado de onda entre trayectorias).
- Regularizacion fisica diferenciable mediante penalizacion Laplaciana de curvatura espacio-temporal en forma cerrada.
- Modos de ejecucion alternativos: atencion en tiempo continuo con coste O(log L) en profundidad y escaneo asociativo lineal O(L).
- Integracion con PyTorch (`PadongModel`, forward con `x` y `dt`, retropropagacion a traves de estados de onda y amortiguadores).
- No dispone de generacion de texto, vision, audio, tool calling, capacidad agente ni soporte multilingue: es un modelo numerico para secuencias.

## Casos de uso

- Prediccion de trayectorias peatonales en ciudades inteligentes: el modelo procesa series irregulares de posiciones con `dt` variable y predice el desplazamiento futuro con bajo ADE (0.1710 en el benchmark reportado), util para sistemas de alerta y planificacion de cruces.
- Modelado de sensores IoT asincronos: lecturas con marcas de tiempo no uniformes entran directamente como `dt`, evitando remuestreo artificial que distorsiona la dinamica.
- Extrapolacion de series de osciladores en ingenieria y fisica aplicada: sistemas mecanicos o electricos amortiguados donde la prediccion a horizontes lejanos requiere respetar la estructura fisica (0.4028 NRMSE en el benchmark de comparacion).
- Trazabilidad y seguimiento de objetos con radar o LiDAR: la arquitectura maneja huecos temporales arbitrarios entre detecciones, tipicos de escaneos no uniformes.
- Monitorizacion industrial de maquinaria: modelado de señales vibracionales o termicas con muestreo irregular para deteccion de anomalias mediante prediccion a corto plazo.
- Regularizacion informada por fisica en ensayos de simulacion: `laplacian_penalty()` incorpora curvatura espacio-temporal al objetivo de entrenamiento en modelos hibridos datos-simulacion.
- Investigacion en arquitecturas de secuencia: el modelo actua como banco de pruebas para comparar atencion en tiempo continuo frente a ODE-based como `ContiFormer`, con ventajas reportadas de velocidad y memoria.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y los benchmarks con 10 semillas publicados por los autores en GitHub.

| Tarea / benchmark | Resultado Padong | Referencia | Notas |
|---|---|---|---|
| `ETH/UCY+JAAD` Motion forecasting | 0.1710 ADE | 7 comparadores externos | 10/10 victorias en semillas, p < 0.001 |
| Extrapolacion de oscilador amortiguado fuera de rango | 0.4028 NRMSE | No disponible | Tarea de extrapolacion |
| Eficiencia de ejecucion a L = 4096 | 2,98 veces mas rapido que `ContiFormer` | `ContiFormer` (basado en ODE) | Medida de velocidad |
| Memoria pico a L = 4096 | 66,6 % menor que `ContiFormer` | `ContiFormer` | VRAM pico |

No se han publicado en la informacion proporcionada resultados de benchmarks estandar de lenguaje como MMLU, HumanEval o GSM8K; el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende de las dimensiones (`in_features`, `d_model`, `num_layers`, `num_heads`) y de la longitud L, con ahorro reportado del 66,6 % de VRAM pico frente a `ContiFormer` a L = 4096.
- GPU recomendadas: no disponibles de forma especifica; el modelo usa PyTorch con ejecucion en CPU o CUDA (`cuda if torch.cuda.is_available()`) y el ejemplo de `Quickstart` emplea dimensiones pequenas (D = 16, d_model = 64, 2 capas), compatibles con GPUs de consumo.
- Cabida en GPU de consumo: si, para las configuraciones pequenas del ejemplo y longitudes moderadas; no hay estimacion oficial para configuraciones grandes.
- Opciones de despliegue: libreria PyTorch `padong` instalable via PyPI (`pip install padong`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras absolutas; solo la comparativa relativa (2,98 veces mas rapido que `ContiFormer` a L = 4096).

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto / coste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Padong | Tiempo continuo con interferencia de ondas amortiguadas, solver-free | No disponible | O(log L) profundidad paralela; modo O(L); experimentos a L = 4096 | MIT | PyPI, GitHub, arXiv |
| ContiFormer | Tiempo continuo basado en ODE | No disponible | Comparador de los autores; 2,98 veces mas lento que Padong a L = 4096 | No disponible | No disponible en la informacion |
| Mamba / SSM clasicos | Espacios de estado selectivos en tiempo discreto | No disponible | O(L) en secuencia | Apache 2.0 (en variantes publicas) | Disponible en hubs publicos |
| RoPE-Transformer estandar | Atencion con posiciones rotatorias en rejilla discreta | No disponible | Caso limite equivalente segun Theorem 1 de Padong | Variable | Ampliamente disponible |

La comparativa se limita a lo documentado; la model card cita 7 comparadores externos en `ETH/UCY+JAAD` y a `ContiFormer` como referencia de eficiencia, pero no enumera sus nombres ni sus resultados en el texto disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni multimodal: no genera texto, codigo ni imagenes; no aplica el concepto de sesgos de datos textuales.
- La model card no publica numero de parametros, tamanos de checkpoint ni datos de entrenamiento (tokens, composicion, RLHF/DPO), lo que limita la reproducibilidad de comparaciones frente a modelos fundacionales.
- El ahorro de VRAM (66,6 %) y velocidad (2,98 veces) son cifras autoinformadas por los autores en sus propios benchmarks; no hay evaluacion independiente en la informacion disponible.
- Las garantias de causalidad y acotacion dependen de supuestos formales (Δt_min > 0, reinicio de episodios con mᵢ ∈ {0, 1}); con datos que violen esos supuestos, las garantias no se aplican.
- Licencia MIT: uso comercial permitido, sin restricciones conocidas, pero requiere atribucion y conservacion del aviso de copyright.
- Riesgo de sobreajuste a las tareas evaluadas (12 tareas, 10 semillas) y a dominios fisicos concretos (movimiento peatonal y osciladores amortiguados); la generalizacion fuera de esos dominios no esta verificada.
- La longitud de contexto no tiene limite publicado; el coste y la calidad a secuencias muy largas no estan caracterizados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yumakemore/Padong
- Preprint arXiv: https://arxiv.org/abs/2612.38462
- Preprint Zenodo (DOI de concepto): https://doi.org/10.5281/zenodo.25516008
- Codigo fuente y benchmarks (GitHub): https://github.com/yumakemore/Padong
- Archivo de software Zenodo (DOI de concepto): https://doi.org/10.5281/zenodo.24968225
- Paquete PyPI: https://pypi.org/project/padong/
- DOI arXiv: https://doi.org/10.48550/arXiv.2612.38462
