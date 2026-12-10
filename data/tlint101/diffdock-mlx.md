# Tlint101/DiffDock-MLX

## Resumen

DiffDock-MLX es una conversión de los pesos oficiales de DiffDock-L (v1.1) al formato MLX, pensada para ejecutar docking molecular ciego sobre Apple Silicon sin depender de PyTorch. DiffDock es un método de docking basado en difusión desarrollado por el grupo de Regina Barzilay y Tommi Jaakkola en el MIT, publicado en ICLR 2023 y extendido en DiffDock-L (ICLR 2024). El repositorio lo mantiene el usuario Tlint101 y no aporta un modelo nuevo: empaqueta los checkpoints originales en `.safetensors` FP32 para que la implementación DiffDock-MLX pueda cargarlos de forma nativa.

El sistema consta de dos redes: un modelo de scoring de 30,2 millones de parámetros que predice el campo de fuerzas de difusión sobre las poses del ligando, y un modelo de confianza de 4,8 millones de parámetros que puntúa y ordena las poses generadas. Ambos operan sobre representaciones de grafo equivariantes y emplean ESM-2 (650M) para las secuencias proteicas, que se descarga por separado.

La relevancia de esta ficha es acotada: no se trata de un LLM sino de un modelo científico de dominio específico, con un repositorio de 0,1 GB, sin descargas ni interacciones registradas, y cuyo interés principal es habilitar inferencia en hardware Apple mediante MLX. No hay información sobre datos de entrenamiento propios ni sobre evaluación adicional más allá de la que aportan los papers originales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GNN equivariante con difusión (score model) más red de confianza; dos componentes separados |
| Parámetros totales | 35.001.052 (30.225.026 score model + 4.773.026 confidence model) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la longitud de secuencia proteica no se documenta en la información disponible) |
| Tipos de cuantización | FP32 (único formato publicado) |
| Idiomas soportados | no disponible (modelo de dominio científico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

DiffDock formula el docking molecular como un proceso de difusión generativa sobre el espacio de poses (traslación, rotación y torsiones del ligando). El modelo de scoring es una red neuronal de grafos equivariante a rotaciones y traslaciones que, dado un complejo proteína-ligando, estima el campo de puntuaciones para revertir el ruido. Sobre él, el modelo de confianza predice la probabilidad de que una pose muestreada esté cerca de la estructura cristalográfica correcta, lo que permite ordenar y filtrar candidatos. DiffDock-L (v1.1) introduce mejoras de generalización hacia bolsillos nuevos, según el paper arXiv:2402.18396.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset (presumiblemente PDBbind y variantes, según los papers originales, aunque esto no se confirma en la model card) ni si hubo ajuste por RLHF u otro tipo de refinamiento. La conversión a MLX preserva los pesos FP32 originales sin recuantizar; no se documentan innovaciones de decodificación especulativa ni atención lineal, que no aplican a este tipo de modelo.

## Capacidades

- Predicción de poses de docking molecular ciego (sin conocer el bolsillo de unión) para complejos proteína-ligando.
- Generación de múltiples poses candidatas mediante muestreo por difusión.
- Puntuación y ordenación de poses con el modelo de confianza.
- Procesamiento de secuencias proteicas mediante ESM-2 (650M), descargado aparte.
- Ejecución en Apple Silicon mediante MLX, sin PyTorch.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües, de visión, audio ni modo de pensamiento.

## Casos de uso

- Cribado virtual en equipos de sobremesa con chip Apple: ejecutar docking ciego de compuestos candidatos sobre una diana terapéutica sin GPU dedicada, aprovechando la conversión MLX para portátiles y Mac Studio.
- Reproducción de experimentos de los papers DiffDock y DiffDock-L en entornos sin CUDA: útil para validar resultados en un Mac antes de escalar a clúster.
- Docencia y formación en docking basado en aprendizaje profundo: el repositorio ligero (0,1 GB) y la licencia MIT permiten distribuir el modelo en materiales de curso.
- Prototipado rápido de pipelines de descubrimiento de fármacos: integrar la inferencia MLX en scripts de Python nativos de macOS para iterar sobre configuraciones de muestreo.
- Evaluación comparativa de métodos de docking: usar las poses generadas como referencia frente a herramientas clásicas como AutoDock Vina en estudios metodológicos.
- Desarrollo de aplicaciones de escritorio para químicos computacionales: empaquetar el modelo en una app macOS que realice docking local sin enviar estructuras a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de éxito de docking (por ejemplo, porcentaje de poses con RMSD inferior a 2 Å) ni comparaciones cuantitativas con otros métodos; los papers originales sí las contienen, pero no se reproducen aquí.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos suman unos 35 millones de parámetros en FP32, aproximadamente 140 MB; el consumo real dominante proviene de ESM-2 (650M, varios cientos de MB en FP32) y de los tensores intermedios de los grafos.
- GPU recomendadas: el modelo está diseñado para Apple Silicon (series M1, M2, M3, M4); en otras plataformas habría que usar la implementación PyTorch original.
- Cabe en cualquier Mac con Apple Silicon; no requiere GPU dedicada.
- Opciones de despliegue: MLX a través del repositorio DiffDock-MLX; la implementación oficial PyTorch (gcorso/DiffDock) sigue siendo la vía para CUDA.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| DiffDock-MLX (este) | 35 M (score + confidence) | Difusión + GNN equivariante, MLX | MIT | Hugging Face, repo GitHub |
| DiffDock-L original (PyTorch) | 35 M | Difusión + GNN equivariante | MIT | GitHub gcorso/DiffDock |
| AutoDock Vina | no aplica (método clásico) | Búsqueda y función de scoring empírica | GPL | Ampliamente distribuido |

La comparación con Vina es cualitativa: se trata de paradigmas distintos (aprendizaje profundo frente a scoring empírico). No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni mantiene conversaciones; cualquier uso en ese sentido es inadecuado.
- Solo se publican pesos en FP32; no hay versiones cuantizadas, lo que limita optimizaciones de memoria.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia de validación por parte de la comunidad.
- La calidad del docking depende de la implementación DiffDock-MLX y de la descarga correcta de ESM-2; errores en esa dependencia invalidan los resultados.
- Riesgo de poses incorrectas en bolsillos poco representados en los datos de entrenamiento originales; el propio DiffDock-L aborda este problema pero no lo elimina.
- Licencia MIT permite uso comercial, pero se debe preservar la atribución a los autores originales y a Meta AI por ESM-2.
- No hay información sobre sesgos ni sobre limitaciones idiomáticas porque el modelo no procesa lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/Tlint101/DiffDock-MLX
- Repositorio DiffDock-MLX: https://github.com/tlint101/DiffDock-MLX
- Repositorio oficial DiffDock: https://github.com/gcorso/DiffDock
- Paper DiffDock (ICLR 2023): https://arxiv.org/abs/2210.01776
- Paper DiffDock-L (ICLR 2024): https://arxiv.org/abs/2402.18396
- ESM-2 en Hugging Face: https://huggingface.co/facebook/esm2_t33_650M_UR50D
