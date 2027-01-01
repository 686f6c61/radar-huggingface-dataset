# resoajoe/zero-decode-temporal-sfu

## Resumen

`resoajoe/zero-decode-temporal-sfu` es un clasificador ONNX de 221,8 KB orientado a forense de vídeo que opera directamente sobre pares consecutivos de bloques DCT cuantizados de tramas I (`[qDCT(t-1), qDCT(t), |ΔqDCT|]`) sin decodificar la trama a píxeles RGB. El autor, `resoajoe`, lo presenta como un "firewall" temporal con cuatro cabeceras especializadas: generación sintética, parpadeo por intercambio facial, congelado de repetición y macrobloques de códec.

El problema que aborda es la detección de manipulaciones que solo se manifiestan en la dimensión temporal (flicker entre fotogramas, congelados de replay), donde los modelos de visión por fotograma individual fallan. Al trabajar sobre coeficientes DCT ya presentes en el flujo comprimido, evita el coste de decodificación y alcanza 4.837 pares por segundo en un único núcleo de CPU (0,207 ms por par).

Es relevante porque propone un punto de integración en la cadena de ingestión de vídeo (antes del decodificador) con un coste computacional mínimo, y publica métricas de validación zero-shot sobre datos no vistos (`SDXL-Turbo` y pares de CelebA). No es un modelo generativo ni un LLM: no tiene parámetros en miles de millones ni ventana de contexto en tokens, y el repositorio figura con 0 GB declarados en la ficha de Hugging Face pese al tamaño de 221,8 KB indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ONNX sobre características DCT temporales (tipo de red no especificado) |
| Parametros totales | no disponible (tamano del artefacto: 221,8 KB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; opera sobre pares de 2 fotogramas (t-1, t) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (según el tag `onnx`); no se indica si se distribuyen también safetensors o pesos PyTorch |

## Arquitectura y entrenamiento

El modelo consume tripletas formadas por los coeficientes DCT cuantizados de bloques 8×8 de trama I en el instante t-1, los del instante t y la diferencia absoluta `|ΔqDCT|` entre ambos. Sobre esa representación temporal se entrenan cuatro cabeceras independientes: `synthetic_gen`, `temporal_swap_flicker`, `temporal_replay_freeze` y `codec_macroblock`. El pipeline declarado es `zero-decode`, es decir, no hay etapa de reconstrucción a RGB entre la entrada comprimida y la inferencia.

No se documentan en la información disponible el número de capas, el tipo exacto de capa (MLP, CNN 1D, atención), el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables a un clasificador de este tipo). La model card sí indica que la evaluación se realizó en modo zero-shot sobre pares no vistos de `SDXL-Turbo` y CelebA, y que la cabecera `temporal_swap_flicker` se entrenó y evaluó con pares simulados de intercambio facial con desajuste de color y de frontera por fotograma. La diferencia máxima absoluta entre la implementación PyTorch y la exportación ONNX es de 1,53e-05.

## Capacidades

- Clasificación binaria de manipulación sobre pares de fotogramas I comprimidos, sin decodificación a píxeles.
- Detección de contenido generado sintéticamente (`synthetic_gen`).
- Detección de flicker temporal por intercambio facial (`temporal_swap_flicker`).
- Detección de ataques de replay congelado (`temporal_replay_freeze`).
- Detección de artefactos de macrobloque de códec (`codec_macroblock`).
- Inferencia en CPU: 4.837 pares por segundo en un núcleo, 0,207 ms por par.
- Exportación a ONNX con equivalencia numérica respecto a PyTorch (1,53e-05 de diferencia máxima absoluta).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión genérica, audio ni capacidades multilingües: es un clasificador de señal.

## Casos de uso

- Moderación en plataformas de vídeo: insertar el clasificador antes del decodificador para marcar subidas con flicker facial o congelados de replay sin incurrir en el coste de decodificar cada flujo; la tasa de 4.837 pares por segundo en un núcleo permite filtrar catálogos completos en paralelo.
- Verificación de identidad en videollamada: combinar la salida de `temporal_swap_flicker` y `temporal_replay_freeze` con una prueba de liveness por desafío-respuesta física, tal como recomienda el propio autor, para detectar deep-live-cam en tiempo real.
- Control de integridad en archivos de vigilancia: detectar tramos congelados o repetidos en grabaciones CCTV donde el almacenamiento se ha manipulado, analizando directamente los coeficientes DCT del contenedor.
- Antifraude en KYC remoto: procesar los pares de fotogramas del vídeo de prueba de vida antes de la extracción de rasgos, de modo que la decisión final combine señales de píxel y señales temporales.
- Auditoría de material periodístico: revisión rápida de archivos aportados por terceros para señalar posibles inserciones generativas antes de una verificación manual más profunda.
- Detección de anomalías de transcodificación: la cabecera `codec_macroblock` (AUC 1,0000 en el conjunto de evaluación) sirve para identificar flujos recomprimidos de forma anómala, útil en pipelines de distribución de contenido.
- Filtrado previo en granjas de servidores sin GPU: al ser un artefacto ONNX de 221,8 KB y ejecutarse en CPU, puede desplegarse como paso de precribado en nodos de ingestión donde no hay aceleradores disponibles.

## Benchmarks y rendimiento

Evaluación zero-shot sobre pares no vistos de `SDXL-Turbo` y CelebA, según la model card del autor:

| Cabecera | ROC-AUC | AP | EER | AUC escalar temporal | Margen frente a escalar |
|---|---:|---:|---:|---:|---:|
| `synthetic_gen` | 0.9991 | 0.9989 | 1.12% | 0.7020 | +0.2971 |
| `temporal_swap_flicker` | 0.9994 | 0.9967 | 1.82% | 0.7325 | +0.2669 |
| `temporal_replay_freeze` | 0.9935 | 0.9853 | 3.30% | 0.7982 | +0.1953 |
| `codec_macroblock` | 1.0000 | 1.0000 | 0.00% | 0.8239 | +0.1761 |
| Media macro de las 4 cabeceras | 0.9980 | 0.9952 | no disponible | 0.7641 | +0.2339 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es lingüístico.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el artefacto ONNX ocupa 221,8 KB y está pensado para ejecutarse en CPU.
- GPU recomendadas: no se especifican; no es necesario acelerador gráfico.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el cuello de botella es la lectura del flujo comprimido, no el cálculo.
- Opciones de despliegue: runtime de ONNX (ONNX Runtime) o cualquier ejecutor compatible con ONNX; no hay indicios de soporte en vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput declarados: 0,207 ms por par y 4.837 pares por segundo en un núcleo de CPU.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. La model card únicamente contrasta el rendimiento de las cabeceras frente a un "escalar temporal" interno (columna de margen), no frente a otros clasificadores publicados.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `resoajoe/zero-decode-temporal-sfu` | no disponible (221,8 KB ONNX) | pares de 2 fotogramas | ROC-AUC media macro 0.9980 en evaluación zero-shot del autor | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cabecera `temporal_swap_flicker` se entrenó y evaluó con pares simulados de intercambio facial con desajuste de color y de frontera; el propio autor advierte de que los flujos reales de deep-live-cam con suavizado temporal deben combinarse con liveness por desafío-respuesta física.
- Solo analiza tramas I en pares consecutivos; el comportamiento ante secuencias con largos intervalos entre tramas I, GOP cerrados, vídeo entrelazado o tasas de refresco atípicas no está documentado.
- No se especifica la composición del conjunto de entrenamiento ni si incluye códecs distintos de los usados en evaluación (H.264/HEVC/VP9/AV1), por lo que el rendimiento en otros códecs es desconocido.
- Riesgo de alucinación: no aplica en sentido lingüístico, pero sí existe riesgo de falsos positivos en contenido comprimido con artefactos de macrobloque legítimos o en vídeo con baja tasa de fotogramas.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución del aviso de copyright, sin garantía de ningún tipo.
- El repositorio no declara pipeline ni idiomas, no incluye información sobre cuantización y figura con tamaño de 0 GB en la ficha de Hugging Face, lo que puede indicar que los pesos no están presentes en el repo o que el contenedor informado no se ha actualizado; conviene verificar la disponibilidad real de los archivos antes de integrarlo en producción.
- Sin descargas ni valoraciones registradas: no existe evidencia externa independiente de su rendimiento al margen de las métricas publicadas por el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/resoajoe/zero-decode-temporal-sfu
- Demo de liveness recomendada por el autor (respuesta a desafío física): https://huggingface.co/spaces/resoajoe/verifyme-pq-live
