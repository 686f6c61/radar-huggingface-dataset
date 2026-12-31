# wmsr22/Divide2Unite

## Resumen

ASTRA (Adversarial Sliced Temporal Robust Attention) es un método de investigación publicado bajo el repositorio `wmsr22/Divide2Unite`, asociado al artículo "Divide to Unite: Adaptively Partitioned Self-Attention with Feature-Level Perturbation and Consistency Learning for Adversarial Robustness". No es un modelo de lenguaje preentrenado con pesos publicados, sino un módulo de atención y un conjunto de utilidades de entrenamiento y evaluación orientadas a mejorar la robustez adversarial de modelos transformer de texto.

El componente central es una atención particionada adaptativamente: divide la secuencia en K porciones de masa semántica aproximadamente igual, calcula resúmenes por porción y los fusiona mediante atención o concatenación. Para hacer diferenciable la partición, emplea un estimador straight-through (STE) que combina fronteras duras y pertenencias suaves a cuantiles. Se acompaña de perturbación a nivel de características (`dirpert.py`), términos de consistencia (`tac.py`) y un evaluador PGD-20 en el espacio de embeddings.

Su relevancia radica en que ofrece una implementación reproducible y verificable (con suite de gradientes y tests unitarios) para estudiar robustez adversarial en clasificación de texto. El ejemplo de entrenamiento usa `sst2` con backbone `microsoft/deberta-base`, lo que indica que el backbone no forma parte del repositorio: el usuario debe aportarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención particionada adaptativamente (ASTRA) sobre backbone externo; ejemplo con DeBERTa-base |
| Parametros totales | no disponible (depende del backbone; DeBERTa-base tiene ~139 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por el backbone) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (ejemplo de entrenamiento en inglés: `sst2`) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible; el repositorio publica código Python (`modules.py`, `dirpert.py`, `tac.py`, `model.py`, `attack.py`, `train_eval.py`, `test_astra_gradients.py`) |

Parámetros de configuración relevantes expuestos en la línea de comandos:

| Parametro | Descripcion |
|---|---|
| `K` | Número de porciones adaptativas (control libre de partición con `K=1`) |
| `eps` / `gamma` | Presupuestos de perturbación adversarial (ejemplo: 0.03 / 0.015) |
| `M` / `r` | Configuración de proyección (ejemplo: `M=3`, `r=64`) |
| `alpha`, `beta`, `lam` | Pesos de pérdidas (ejemplo: 1.0, 0.5, 0.2) |
| `tau_s` | Temperatura del término suave (ejemplo: 0.05) |
| `proj_mode` | `svd`, `pca`, `linear`, `random`, `none` |
| `slicing mode` | `ste`, `hard_frozen`, `fixed_equal` |
| `fusion mode` | `attention`, `concat` |
| `use_pos_weight`, `use_rep`, `use_kl` | Interruptores de ablación individuales |

## Arquitectura y entrenamiento

ASTRA introduce una partición adaptativa de la secuencia en K porciones con masa semántica aproximadamente igual. En forward se calculan fronteras duras (`M^hard`) y pertenencias suaves a cuantiles (`M^soft`), combinadas mediante un straight-through estimator para mantener gradiente end-to-end hacia los parámetros `(w_s, b_s)` durante el pooling y la fusión de resúmenes por porción. La fusión puede ser por atención o por concatenación.

Además de la atención, el repositorio implementa perturbación a nivel de características (`dirpert.py`) con soporte para modos de proyección SVD, PCA, lineal, aleatoria o ninguna, y un término de consistencia (`tac.py`) configurable mediante pesos `alpha`, `beta`, `lam`, temperatura `tau_s` y conmutadores para los términos de representación y KL. La evaluación adversarial utiliza PGD de 20 pasos en norma l_inf sobre embeddings, junto a un perfilador de eficiencia y la utilidad `inspect_slicing()` para estudios de caso.

El pipeline de entrenamiento se invoca desde `train_eval.py`, con ejemplo sobre `sst2` y backbone `microsoft/deberta-base`, y semilla fijada (`--seed 42`). No se indica la composición del dataset de entrenamiento, número de tokens ni si se usaron fases de RLHF o DPO, por lo que esos datos no están disponibles. El repositorio incluye una suite de verificación automática de gradientes y unit tests (`python -m Divide2Unite.test_astra_gradients`).

## Capacidades

- Ingeniería de atención robusta para clasificación de texto adversarialmente manipulable.
- Partición adaptativa de secuencias con fronteras diferenciables vía STE.
- Perturbación de características configurable con cinco modos de proyección (`svd`, `pca`, `linear`, `random`, `none`).
- Términos de consistencia y regularización con pesos ajustables (`alpha`, `beta`, `lam`, `tau_s`).
- Ablaciones granulares: modos de partición (`ste`, `hard_frozen`, `fixed_equal`), modos de fusión (`attention`, `concat`), control sin partición (`K=1`), ponderación posicional por norma de características.
- Evaluación adversarial PGD-20 en l_inf sobre embeddings y perfilador de eficiencia.
- Utilidad de inspección `inspect_slicing()` para análisis cualitativo.
- Soporte para cualquier backbone transformer compatible con el pipeline; probado con DeBERTa-base.
- No incorpora tool calling, function calling, agentes, multimodalidad ni capacidades multilingües documentadas.

## Casos de uso

- Clasificación robusta de reseñas (`sst2`): el pipeline de ejemplo entrena con `eps=0.03` y `gamma=0.015` sobre `microsoft/deberta-base`, replicando el setup con el que se evalúa la robustez frente a perturbaciones en embeddings.
- Evaluación adversarial reproducida: usar `attack.py` con PGD-20 en l_inf para medir el rendimiento bajo ataque de un checkpoint propio, y comparar partición adaptativa (`K=4`, `ste`) frente a `fixed_equal` y `K=1`.
- Estudio de ablaciones publicables: alternar `proj_mode` (`svd`/`pca`/`linear`/`random`/`none`) y `use_rep`/`use_kl` para cuantificar contribuciones independientes de cada componente.
- Auditoría de modelos de terceros: integrar el evaluador PGD-20 como prueba de robustez de checkpoints en pipelines de validación antes de desplegar en producción.
- Investigación en seguridad de NLP: analizar cómo la partición por masa semántica afecta la transferibilidad y resistencia a ataques en tareas de clasificación.
- Prototipado de nuevas variantes de atención robusta: reutilizar `modules.py` como base para experimentos con STE y partición de cuantiles diferenciables.
- Reproducción de experimentos mediante los tests de gradientes para asegurar que los cambios no rompen la diferenciabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del backbone; con DeBERTa-base (~139 M parámetros) en fp16 cabe en menos de 1 GB, pero esa cifra no está confirmada en la información del repositorio.
- GPU recomendadas: no disponible.
- Uso en GPU de consumo: viable en principio con el backbone de ejemplo (DeBERTa-base), aunque no está documentado por el autor.
- Opciones de despliegue: el repositorio no ofrece formatos de peso ni servidores de inferencia; se integra como código Python en un pipeline de entrenamiento/evaluación. vLLM, llama.cpp, Ollama o TGI no están soportados ni mencionados.
- Latencia y throughput: no disponibles; solo se menciona un perfilador de eficiencia sin valores publicados.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables ni métricas de referencia en la información del repositorio.

## Limitaciones y advertencias

- El repositorio no publica pesos entrenados: es implementación de código, no un modelo listo para usar.
- Las métricas de robustez y los resultados del artículo no figuran en la model card; no hay números verificables aquí.
- El backbone debe ser aportado por el usuario (ejemplo: `microsoft/deberta-base`), por lo que el contexto máximo queda definido por ese backbone.
- Idiomas soportados no declarados; el único ejemplo disponible entrena en inglés (`sst2`).
- Licencia Apache-2.0 permite uso comercial con las obligaciones habituales (inclusión del aviso de licencia y cambios documentados), pero la idoneidad en producción no está demostrada.
- Riesgo de alucinación no aplica a tareas de clasificación; en cambio, los ataques evaluados son en espacio de embeddings y no cubren perturbaciones a nivel de token o de redacción.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia externa de reproducibilidad más allá de la suite de tests incluida.
- Las cifras de `eps`, `gamma`, `M`, `r`, `alpha`, `beta`, `lam`, `tau_s` son las del ejemplo de línea de comandos y no necesariamente valores óptimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wmsr22/Divide2Unite
- Repositorio de código: https://huggingface.co/wmsr22/Divide2Unite (archivos `modules.py`, `dirpert.py`, `tac.py`, `model.py`, `attack.py`, `train_eval.py`, `test_astra_gradients.py`)
- Paper: no disponible en la información proporcionada (título referenciado: "Divide to Unite: Adaptively Partitioned Self-Attention with Feature-Level Perturbation and Consistency Learning for Adversarial Robustness")
- Backbone de ejemplo: https://huggingface.co/microsoft/deberta-base
