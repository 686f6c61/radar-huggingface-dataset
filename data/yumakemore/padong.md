# yumakemore/Padong

## Resumen

Padong es una arquitectura neuronal de secuencias en tiempo continuo, sin resolucion de ecuaciones diferenciales, orientada a series temporales irregulares y sistemas dinamicos oscilatorios. La desarrollan Byunggu Yu y Justin Kim, y se distribuye como modelo y paquete Python (`padong`) bajo licencia MIT.

El modelo combina interferencia de ondas amortiguadas no locales (`PadongInterference`) sobre intervalos fisicos arbitrarios Δτᵢⱼ = τᵢ − τⱼ con integracion asociativa consecutiva de ondas (`DAWINLinear`) en profundidad paralela O(log L). Su aportacion teorica principal es demostrar que la atencion con RoPE emerge como el limite sin friccion y con rejilla uniforme de la interferencia de ondas amortiguadas, ademas de garantizar causalidad estricta en tiempo continuo y estados acotados.

Es relevante porque ataca el problema de las trayectorias asincronas (sensores con marcas de tiempo irregulares, movimiento peatonal, osciladores amortiguados) sin recurrir a ODE solvers, con mejor error que comparadores ODE y un coste computacional menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arquitectura neuronal de secuencias en tiempo continuo; interferencia de ondas amortiguadas no locales (`PadongInterference`) + integracion asociativa de ondas (`DAWINLinear`); equivalente a RoPE en el limite sin friccion |
| Parametros totales | no disponible (configurable via `in_features`, `out_features`, `d_model`, `num_layers`, `num_heads`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; evaluado hasta L = 4.096 en benchmarks de eficiencia |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico para series temporales, no linguístico) |
| Licencia | MIT |
| Formato de pesos | no disponible (se distribuye como libreria PyTorch instalable con `pip install padong`) |

## Arquitectura y entrenamiento

Padong es una arquitectura de secuencias en tiempo continuo que no requiere resolver una ODE: la etapa 1 aplica interferencia de ondas amortiguadas no locales sobre los intervalos fisicos transcurridos Δτᵢⱼ = τᵢ − τⱼ, y la etapa 2 realiza integracion asociativa consecutiva de ondas mediante `DAWINLinear`, alcanzando profundidad paralela O(log L). Existe una variante `Padong-Linear` con escaneo asociativo O(L) (`linear_scan=True`). Los teoremas 2 y 3 garantizan causalidad estricta con reinicio de episodio (mᵢ ∈ {0, 1}) y acotacion de los estados de onda cuando los intervalos de muestreo positivos tienen un minimo Δt_min > 0.

El teorema 1 establece que los logits de atencion con RoPE estandar emergen identicamente como el limite sin friccion y con rejilla uniforme (γₕ → 0⁺, τᵢ = i) de la etapa 1. El entrenamiento se evalua con 10 semillas en 12 tareas; la informacion disponible no detalla el numero de tokens ni la composicion del dataset, ni si se empleo RLHF o DPO (no aplica a un modelo numerico de este tipo). Incluye una penalizacion de curvatura espacio-temporal en forma cerrada (`model.laplacian_penalty()`) para regularizar la trayectoria.

## Capacidades

- Prediccion y extrapolacion de trayectorias en tiempo continuo con intervalos de observacion irregulares (variable `dt` por paso).
- Modelado de sistemas dinamicos y osciladores amortiguados, incluida extrapolacion fuera de rango.
- Interferencia no local sobre huecos temporales arbitrarios, con causalidad estricta.
- Integracion asociativa en profundidad O(log L) y variante lineal O(L).
- Penalizacion de curvatura espacio-temporal en forma cerrada para regularizacion.
- Soporte de backpropagation completo a traves de los estados de onda y amortiguamiento.
- No dispone de generacion de texto, codigo, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Prediccion de movimiento peatonal: el modelo consume secuencias de posiciones con marcas de tiempo irregulares (`x`, `dt`) y predice trayectorias futuras; en el benchmark ETH/UCY+JAAD Motion obtiene 0.1710 ADE, el mejor resultado frente a 7 comparadores.
- Extrapolacion de osciladores amortiguados: para senales fisicas con amortiguamiento (muelles, circuitos, estructuras), el modelo extrapola fuera del rango observado con 0.4028 NRMSE, util en monitorizacion predictiva.
- Series temporales de sensores asincronos: datos de IoT o telemetria con frecuencias de muestreo variables se procesan directamente con `dt` positivo por paso, sin remuestreo a rejilla uniforme.
- Modelado de sistemas dinamicos con regularizacion fisica: la `laplacian_penalty()` impone suavidad espacio-temporal, adecuada para simulacion reducida o identificacion de sistemas.
- Procesamiento de secuencias largas: con profundidad O(log L) y la variante lineal O(L), es viable para ventanas de hasta 4.096 pasos con menor VRAM que enfoques ODE (66,6 % menos de VRAM pico frente a ContiFormer).
- Investigacion en arquitecturas de atencion continua: sirve como banco de pruebas para estudiar la relacion entre RoPE y la interferencia de ondas amortiguadas (teorema 1).
- Forecasting financiero o de demanda con marcas temporales irregulares: la causalidad estricta y el reinicio de episodio permiten partir series en episodios sin fuga de informacion.

## Benchmarks y rendimiento

| Tarea / metrica | Padong | Comparadores |
|---|---|---|
| ETH/UCY+JAAD Motion (ADE) | 0.1710 | Mejor en 10/10 semillas frente a 7 comparadores externos (p < 0.001) |
| Extrapolacion de oscilador amortiguado (NRMSE) | 0.4028 | no disponible |
| Eficiencia a L = 4.096 | 2,98× mas rapido que ContiFormer | 66,6 % menos VRAM pico que ContiFormer |

No se han publicado resultados detallados por tarea del resto de las 12 tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma absoluta; el modelo es configurable (`d_model`, `num_layers`, `num_heads`), por lo que el consumo depende de la configuracion.
- GPU recomendadas: no disponible; el quickstart usa CUDA si esta disponible y CPU en caso contrario.
- Cabe en GPU consumer: si, con configuraciones pequenas como la del ejemplo (`d_model=64`, `num_layers=2`, `num_heads=4`), aunque no se especifica un minimo de VRAM.
- Despliegue: paquete Python `padong` sobre PyTorch (`pip install padong`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: a L = 4.096 es 2,98× mas rapido que ContiFormer; no se dan cifras absolutas de latencia ni tokens/s.

## Comparativa con modelos similares

| Modelo | Enfoque | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Padong | Tiempo continuo sin solver (ondas amortiguadas + integracion asociativa) | Evaluado hasta L = 4.096 | 0.1710 ADE en ETH/UCY+JAAD; 0.4028 NRMSE en osciladores | MIT | PyPI + GitHub + Zenodo |
| ContiFormer | Tiempo continuo basado en ODE | no disponible | 2,98× mas lento y 66,6 % mas VRAM pico que Padong a L = 4.096 | no disponible | no disponible |
| Otros 6 comparadores externos del benchmark | no disponible | no disponible | Peores que Padong en 10/10 semillas (p < 0.001) | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo numerico de series temporales: no es un modelo de lenguaje ni soporta texto, codigo o vision.
- Requiere intervalos de muestreo positivos con un minimo Δt_min > 0 para garantizar la acotacion de estados (teorema 3); el primer paso usa `dt[:, 0] = 0.0`.
- Los resultados se reportan con 10 semillas en 12 tareas, pero la informacion disponible no detalla todas las metricas por tarea.
- No se especifican sesgos, riesgo de alucinacion ni limitaciones de contexto mas alla de L = 4.096 evaluado.
- Licencia MIT: permite uso comercial, pero no se detallan restricciones adicionales.
- El modelo tiene 0 descargas y 2 likes en Hugging Face en el momento de la consulta; es un proyecto de investigacion reciente (2026) sin validacion amplia en produccion.
- No se proporcionan pesos preentrenados en formatos estandar (safetensors, GGUF); el uso se realiza a traves de la libreria `padong`.

## Enlaces

- Hugging Face: https://huggingface.co/yumakemore/Padong
- Preprint (Zenodo): https://doi.org/10.5281/zenodo.25516008
- Codigo fuente y benchmarks (GitHub): https://github.com/yumakemore/Padong
- Archivo de software (Zenodo): https://doi.org/10.5281/zenodo.24968225
- Paquete PyPI: https://pypi.org/project/padong/
