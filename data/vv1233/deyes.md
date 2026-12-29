# vv1233/DEYES

## Resumen

DEYES (Denoise Everything You Ever Saw) es un modelo de eliminación de ruido para renderizado Monte Carlo desarrollado por Vaibhav Vavilala y D. A. Forsyth, presentado en el paper arXiv 2612.41484 (ICLR 2027). Toma como entrada renderizados con ruido (color HDR lineal, profundidad, normales, albedo y movimiento) y produce color HDR lineal limpio, orientado a la limpieza de trazados de camino con pocas muestras por píxel.

Se distribuye en cuatro variantes: DEYES-default (backbone ConvNeXt-S, no causal, lee 3 fotogramas pasados y 3 futuros) y DEYES-interactive (backbone ConvNeXt-T, causal, para uso interactivo), cada una en versión fp32 y en versión QAT entrenada con INT8. Los pesos están afinados a partir de DINOv3, por lo que la licencia aplicable es la DINOv3 License, no una licencia permisiva.

La relevancia actual radica en que combina priors visuales preentrenados con reconstrucción espacio-temporal de ruido, logrando 35,53 dB (variante default) y 34,70 dB (variante interactive) en el conjunto de prueba Mitsuba con solo 4 muestras por píxel, lo que permite reducir coste computacional en pipelines de renderizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (S para default, T para interactive); red de eliminación de ruido espacio-temporal |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen/vídeo, ventana temporal de 7 fotogramas en default) |
| Tipos de cuantizacion | fp32 e INT8 (variantes QAT con rangos INT8) |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | DINOv3 License (archivo LICENSE.md) |
| Formato de pesos | `.pt` (PyTorch); pesos fp32 y rangos INT8 para TensorRT |

## Arquitectura y entrenamiento

DEYES emplea un backbone ConvNeXt como extractor de características visuales. La variante default usa ConvNeXt-S y procesa una ventana espacio-temporal de 7 fotogramas (3 pasados y 3 futuros), mientras que la variante interactive usa ConvNeXt-T y es causal, pensada para interacción en tiempo real. La entrada consiste en color HDR lineal, profundidad, normales, albedo y, en secuencias, movimiento, con filtro de píxel de caja o de hasta 1 píxel de ancho; la salida es color HDR lineal.

El entrenamiento se realizó sobre Noisebase SampleSet v1 (https://github.com/balintio/noisebase), que no se incluye en el repositorio. Los pesos se afinan a partir de DINOv3 (O. Siméoni et al., 2025), aprovechando sus priors visuales preentrenados. El repositorio incluye además variantes entrenadas con QAT de precisión INT8, que sirven como fuente para la generación de motores TensorRT. El número de tokens de entrenamiento, la composición detallada del dataset y si hubo etapas de RLHF/DPO no están disponibles en la información proporcionada.

## Capacidades

- Eliminación de ruido en renderizados Monte Carlo de trazado de camino (path tracing).
- Reconstrucción espacio-temporal con ventana de 7 fotogramas (default, no causal) o modo causal (interactive).
- Entrada multimodal de renderizado: color HDR lineal, profundidad, normales, albedo y movimiento.
- Salida de color HDR lineal listo para composición o exhibición.
- Variantes cuantizadas INT8 para despliegue acelerado con TensorRT.
- Procesamiento en navegador mediante demo web del proyecto.
- No dispone de capacidades de generación de texto, tool calling ni agentes.

## Casos de uso

- Previsualización en estaciones de trabajo de animación: usar DEYES-interactive en modo causal para limpiar frames de viewport con 4 muestras por píxel y permitir renavegación fluida sin resaltados de ruido.
- Producción de secuencias de ray tracing offline: aplicar DEYES-default sobre secuencias de 7 fotogramas en el postproceso de renders con pocas muestras, reduciendo el coste de trazado respecto a renderizar a muestras altas.
- Integración en motores de render: emplear la versión QAT + TensorRT para añadir eliminación de ruido en tiempo real dentro de motores basados en GPU antes de la presentación final.
- Limpieza de renders arquitectónicos y de producto: usar la entrada de normales, profundidad y albedo para preservar bordes geométricos finos y eliminar el ruido de especulares y sombras con 4 spp.
- Demo interactiva en navegador: desplegar la variante interactive en aplicaciones web (como la demo oficial) para comparar renders ruidosos y limpios de forma educativa o comercial.
- Investigación en eliminación de ruido: reentrenar o afinar las variantes sobre conjuntos propios con Noisebase, usando el código y los comandos de entrenamiento publicados en el repositorio.
- Evaluación comparativa de métodos: someter DEYES-default sobre el test set de Mitsuba (39 escenas, 4 spp) para reproducir las métricas publicadas (35,53 dB / 34,70 dB).

## Benchmarks y rendimiento

Evaluación en conjunto de prueba Mitsuba (39 escenas, 4 muestras por píxel; métrica PSNR):

| Modelo | PSNR (dB) en Mitsuba (39 escenas, 4 spp) |
|---|---|
| DEYES-default (ConvNeXt-S, 3 pasados + 3 futuros) | 35,53 |
| DEYES-interactive (ConvNeXt-T, causal) | 34,70 |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con otros métodos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio de pesos ocupa 0,7 GB, orientativo para fp32.
- GPU recomendadas: no disponibles en la información proporcionada. La existencia de motores TensorRT indica soporte para GPU NVIDIA, pero no se listan modelos concretos.
- Cabida en GPU de consumo: no confirmado en la información disponible; el tamaño del checkpoint (~0,7 GB) sugiera viabilidad en GPU de consumo, pero el requisito memoria no se especifica.
- Opciones de despliegue: PyTorch (`.pt`) y TensorRT a partir de las variantes INT8 QAT; demo web en navegador; el código de inferencia y entrenamiento está en el repositorio DEYES.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado modelos comparables en la información disponible. DEYES se posiciona en la categoría de eliminación de ruido para renderizado Monte Carlo espacio-temporal; no se ofrecen en los datos referencias directas a alternativas.

| Modelo | Backbone | Tipo de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| DEYES | ConvNeXt (S/T) | Color HDR, profundidad, normales, albedo, movimiento | DINOv3 License | Pesos en Hugging Face + demo web |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia DINOv3: no es permisiva. Es obligatorio revisar `LICENSE.md` antes de cualquier uso comercial y cumplir las condiciones de atribución y uso de DINOv3, del que derivan los pesos.
- Sesgos conocidos: no informados en la información disponible.
- Riesgo de artefactos o alucinaciones visuales: como red de eliminación de ruido, no se documenta en la información disponible; los límites concretos remiten al paper.
- Limitaciones de contexto/entrada: la variante default requiere 7 fotogramas (3 pasados y 3 futuros), por lo que no puede usarse en flujos estrictamente causales; para ellos está la variante interactive, con menor calidad (34,70 dB frente a 35,53 dB).
- Restricción de filtro de píxel: la entrada acepta filtro de caja o de hasta 1 píxel de ancho; otros filtros pueden degradar la reconstrucción.
- El dataset de entrenamiento (Noisebase SampleSet v1) no está incluido en el repositorio.
- No es un modelo de lenguaje: no soporta idiomas, texto, tool calling ni agentes.
- Los detalles sobre hardware, latencia y sesgos no están documentados en la información proporcionada y deben consultarse en el paper.

## Enlaces

- Hugging Face: https://huggingface.co/vv1233/DEYES
- Paper: https://arxiv.org/abs/2612.41484
- Página del proyecto: https://deyes-denoise.pages.dev/
- Demo en navegador: https://deyes-webdemo.pages.dev/
- Dataset Noisebase: https://github.com/balintio/noisebase
- BibTeX/autores: Vaibhav Vavilala y D. A. Forsyth (2026)
- DINOv3 (referencia de licencia): O. Siméoni et al., "DINOv3", 2025
