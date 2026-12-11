# udgamlabs/PocketMarket

## Resumen

PocketMarket es un modelo de simulación de riesgo financiero desarrollado por Udgam Labs, orientado a la generación de escenarios estocásticos para carteras multi-activo. No es un modelo de lenguaje ni un generador de texto: es un motor neuronal pequeño (1.442.477 parámetros) que parametriza dinámicamente un motor clásico de riesgo compuesto por volatilidad GJR-GARCH, correlaciones DCC y shocks asimétricos de cola gruesa. Su función es simular trayectorias de precios bajo distintos escenarios de estrés (inflación, subida de tipos, congelación del crédito, pico de volatilidad, caída bursátil) para 10 activos que cubren renta variable estadounidense, small caps, renta variable internacional, bonos estadounidenses, Treasuries a 10 y 2 años, petróleo, dólar, euro y yen.

El modelo se distribuye como dos ficheros ONNX que suman 4,42 MB, lo que permite ejecución íntegra en navegador mediante WebGPU u ONNX Runtime Web, sin servidor. Según la model card, 1.000 trayectorias de 63 días de trading se completan en 216-255 ms en un Mac mini. Está pensado como herramienta de investigación de la *forma* del riesgo (colas gruesas, agrupamiento de volatilidad, inversión de correlaciones), no como predictor de precios ni generador de señales de compra o venta.

La relevancia actual reside en su propuesta de arquitectura híbrida: una red neuronal pequeña que actúa como controlador de los parámetros de un motor econométrico establecido, en lugar de sustituirlo por un generador libre. Esto reduce el coste computacional, mejora la interpretabilidad de los parámetros y permite despliegue en el cliente. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña que parametriza un motor GJR-GARCH + DCC + shocks sesgados de cola gruesa; rollout en bloques de 21 días con modelos `init` y `step` |
| Parametros totales | 1.442.477 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; opera sobre un vector de estado y un vector de shock de 6 dimensiones) |
| Tipos de cuantizacion | no disponible (pesos ONNX en precisión original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (dos ficheros, 4,42 MB en total); también se mencionan safetensors y PyTorch en los tags |
| Activos cubiertos | 10: renta variable EE. UU., small caps, renta variable internacional, bonos EE. UU., Treasuries 10 años, Treasuries 2 años, petróleo, dólar, euro, yen |
| Variables de estado | 10 activos con volatilidad y correlación (rápida y lenta) + 16 indicadores macro y de estrés (yields, curva de tipos, inflación breakeven, OFR Financial Stress Index y sus componentes, CISS del BCE) |
| Vector de shock | 6 dimensiones |
| Horizonte de bloque | 21 días de trading |
| Escenarios predefinidos | inflación y subida de tipos, congelación del crédito, pico de volatilidad, caída bursátil |

## Arquitectura y entrenamiento

PocketMarket combina una red neuronal pequeña con un motor de riesgo econométrico clásico. La red recibe el estado del mercado en una fecha dada: volatilidades y correlaciones recientes de los 10 activos (en dos escalas temporales, rápida y lenta) y 16 indicadores macro y de estrés (rendimientos de bonos, curva de tipos, inflación breakeven, OFR Financial Stress Index con sus componentes y CISS del BCE). A partir de ese estado y de un vector de shock de 6 dimensiones, la red `init` produce los parámetros del motor: deriva (`drift`), término constante de la varianza (`omega`), matriz de correlación regularizada (`R_reg`) y grados de libertad (`nu`) de los shocks. El modelo `step` se invoca una vez por bloque de 21 días de trading (3 llamadas por trimestre, 12 por año) y avanza el estado interno (`cur_v`, `cur_e`, `cur_y`, `cur_Q`) junto con las trayectorias simuladas.

El motor subyacente emplea GJR-GARCH para la volatilidad (con efecto asimétrico: los días malos elevan más la volatilidad que los buenos), correlaciones dinámicas DCC (que permiten que los activos se muevan conjuntamente en una crisis) y shocks sesgados de cola gruesa parametrizados por los grados de libertad `nu`. El rollout es estocástico: el consumidor debe proporcionar las muestras gaussianas (`z_gauss` de forma `[B, 21, 10]`) y chi-cuadrado (`z_chi` de forma `[B, 21, 1]`), lo que hace la simulación reproducible con semilla fija. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon RLHF, DPO u otras técnicas de ajuste; la model card describe el funcionamiento pero no el procedimiento de entrenamiento.

## Capacidades

- Simulación de 1.000 trayectorias de precios para una cartera multi-activo de 10 activos, con horizonte configurable en bloques de 21 días de trading.
- Parametrización dinámica de volatilidad GJR-GARCH con efecto apalancamiento (asimetría entre días buenos y malos).
- Modelado de correlaciones dinámicas DCC, incluyendo inversión de correlaciones en escenarios de crisis.
- Generación de shocks de cola gruesa y sesgados mediante distribución chi-cuadrado con grados de libertad variables.
- Aplicación de escenarios de estrés predefinidos: inflación y subida de tipos, congelación del crédito, pico de volatilidad y caída bursátil.
- Cálculo de métricas de riesgo derivadas: rentabilidad mediana, value at risk al 5 %, expected shortfall al 5 %, percentil 95 de máxima caída (max drawdown).
- Soporte de carteras personalizadas mediante pesos por activo (por ejemplo, `US_EQ=100` o una cartera 60/40).
- Ejecución en navegador mediante WebGPU u ONNX Runtime Web, sin servidor.
- Ejecución en Python mediante ONNX Runtime con integración de `huggingface_hub`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- **Análisis de riesgo de cartera en producción**: integrar el modelo en un pipeline de risk management para generar distribuciones de pérdida a un trimestre (63 días) o un año (252 días) sobre carteras 60/40, renta variable pura o carteras multi-activo, obteniendo VaR y expected shortfall al 5 % de forma reproducible con semilla fija.
- **Stress testing regulatorio y de comité de riesgos**: aplicar los escenarios predefinidos (inflación, congelación del crédito, pico de volatilidad, caída bursátil) para documentar el impacto potencial en la cola de la distribución y comparar la degradación de métricas frente al escenario base.
- **Herramienta interactiva en navegador para educación financiera**: desplegar el modelo en una web con WebGPU para que analistas o estudiantes manipulen pesos de cartera y escenarios en tiempo real, con latencias de 216-255 ms para 1.000 trayectorias de 63 días en hardware de consumo.
- **Validación de modelos de riesgo existentes**: usar las simulaciones como referencia sintética para comparar la forma de la distribución (colas, agrupamiento de volatilidad, correlaciones condicionales) frente a motores internos basados en copulas o Monte Carlo gaussiano.
- **Generación de datos sintéticos para backtesting**: producir trayectorias con colas gruesas y correlaciones que cambian de régimen para alimentar pruebas de algoritmos de asignación de activos o de estrategias de cobertura, evitando el supuesto de normalidad de los generadores gaussianos.
- **Análisis de sensibilidad a shocks macro**: variar el vector de shock de 6 dimensiones para explorar cómo responde la distribución de resultados ante cambios en tipos, inflación o estrés financiero, sin necesidad de recalibrar el motor econométrico manualmente.
- **Prototipado rápido en Python**: usar `simulate.py` con estados históricos (por ejemplo, `--state 2008-10-15`) para reproducir condiciones de mercado pasadas y analizar la distribución de resultados bajo esa configuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de latencia: 216-255 ms para 1.000 trayectorias de 63 días de trading en un Mac mini con WebGPU en Chrome, y menos de 2 segundos para 1.000 trayectorias de un año en CPU de Mac mini. No se proporcionan comparaciones con otros modelos de riesgo ni métricas de calidad predictiva.

## Requisitos de hardware

- **VRAM estimada**: inferior a 100 MB en cualquier configuración; los dos ficheros ONNX suman 4,42 MB y el estado de simulación para 1.000 trayectorias de 10 activos ocupa unos pocos MB adicionales.
- **GPU recomendadas**: cualquier GPU integrada o dedicada con soporte WebGPU (Apple Silicon, Intel Iris Xe, NVIDIA GTX/RTX, AMD Radeon) para ejecución en navegador; para Python, CPU es suficiente y no se requiere GPU.
- **Cabe en GPU de consumo**: sí, en cualquier GPU de consumo de los últimos años e incluso en GPUs integradas; también funciona íntegramente en CPU.
- **Opciones de despliegue**: ONNX Runtime (Python), ONNX Runtime Web con WebGPU o WASM (navegador), y cualquier runtime compatible con ONNX (por ejemplo, integraciones en C++ o Rust). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput**: 216-255 ms para 1.000 trayectorias × 63 días en Mac mini con WebGPU; menos de 2 s para 1.000 trayectorias × 252 días en CPU de Mac mini. El coste escala linealmente con el número de trayectorias y con el número de bloques de 21 días.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. PocketMarket no es un modelo de lenguaje ni un modelo generativo de propósito general, por lo que las comparativas habituales (LLaMA, Mistral, Qwen) no aplican. Tampoco se documentan alternativas de simulación de riesgo basadas en redes neuronales con las que establecer una comparación cuantitativa. Categoría: simulación de riesgo financiero con arquitectura híbrida neuronal-econométrica; comparativa: no disponible.

## Limitaciones y advertencias

- **No es asesoramiento financiero**: la model card indica explícitamente que PocketMarket no predice precios ni rentabilidades y no genera señales de compra o venta; es una herramienta de investigación sobre la forma del riesgo.
- **Resultados estocásticos**: las cifras de VaR, expected shortfall y drawdown varían con la semilla aleatoria; la reproducibilidad exige fijar la semilla y las muestras gaussianas y chi-cuadrado.
- **Cobertura limitada a 10 activos**: no cubre clases como crédito corporativo, materias primas distintas del petróleo, criptoactivos ni renta variable emergente; su uso en carteras con otros activos requiere aproximaciones.
- **Dependencia de la calibración histórica**: el estado de entrada se ancla a fechas concretas (por ejemplo, 30 de noviembre de 2026 o 15 de octubre de 2008) y a los 16 indicadores macro definidos; cambios estructurales del mercado no recogidos en el dataset pueden degradar la calibración.
- **Riesgo de extrapolación en escenarios extremos**: el vector de shock empuja el estado hacia escenarios de estrés, pero no se documenta el rango válido de shocks ni el comportamiento fuera de la distribución de entrenamiento.
- **Sin datos de sesgo ni de validación fuera de muestra**: no se publican métricas de calibración, backtesting regulatorio ni comparación con VaR históricos, por lo que la validación corre a cargo del usuario.
- **Licencia Apache 2.0**: permite uso comercial y modificación con atribución, pero no exime de la responsabilidad sobre las decisiones tomadas a partir de las simulaciones.
- **No apto para producción como único motor de riesgo**: la model card lo posiciona como herramienta de exploración; su uso en cumplimiento regulatorio requeriría validación independiente y documentación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/PocketMarket
- Demo en navegador (Space): https://huggingface.co/spaces/udgamlabs/PocketMarket
- Código en GitHub: https://github.com/udgamlabs/pocketmarket
- Página del modelo en Udgam Labs: https://udgamlabs.com/models/pocketmarket
