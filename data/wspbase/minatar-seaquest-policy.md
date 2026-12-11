# wspbase/minatar-seaquest-policy

## Resumen

`wspbase/minatar-seaquest-policy` es un espejo en formato `wspflow` de un parche de espacio de pesos (weight-space patch) aplicado sobre una red neuronal MLP que juega al entorno Seaquest de MinAtar. No es un modelo de lenguaje: es una politica de aprendizaje por refuerzo representada como un conjunto de diferencias sobre los pesos de una red base. El parche original lo desarrollo Ahmed Dawod en el proyecto `wsplab`, y este espejo lo publica la organizacion `wspbase` con permiso del autor.

La relevancia del artefacto es metodologica: demuestra que es posible mejorar el rendimiento de una red entrenada editando directamente un numero muy pequeno de pesos (32 entradas `float32`) sin gradientes ni entrenamiento adicional. El parche modifica 16 entradas de `W2`, 14 de `b2`, 1 de `W3` y 1 de `b3`, dejando `W1` y `b1` intactos. El resultado es un incremento de retorno medio de 52,13 a 75,74 en 2.000 episodios retenidos.

El repositorio ocupa 0,0 GB y el fichero `patch.safetensors` pesa 2.368 bytes, lo que lo convierte en un artefacto trivial de almacenar y distribuir. Su interes practico esta en servir como ejemplo reproducible de programacion en espacio de pesos y como material de estudio para investigadores que exploran tecnicas de edicion de modelos sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de tres capas (W1, b1, W2, b2, W3, b3) sobre entorno MinAtar Seaquest |
| Parametros totales | no disponible (red base de juguete, tamano no especificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje) |
| Tipos de cuantizacion | no aplica; pesos en `float32` |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `safetensors` (parche de 2.368 bytes) y `edit.npz` (1.477 bytes) en el original |

## Arquitectura y entrenamiento

La red base es un perceptron multicapa de tres capas con matrices `W1`, `W2`, `W3` y sesgos `b1`, `b2`, `b3`, escrito a mano por el autor citado como "GPT-6 Astra" en el Experimento 5 del articulo *Sparks of Weight-Space Programming* (Takehi, Teoh, Zhang y Khattab). No hay entrenamiento por descenso de gradiente en la generacion de este parche: las 32 entradas modificadas se editaron directamente sobre los pesos de la red base, sin retropropagacion ni ajuste fino.

La innovacion tecnica es precisamente la ausencia de entrenamiento. El parche documenta una edicion quirurgica de pesos en `float32` que produce una mejora medible y estadisticamente confirmada. El proceso de conversion de `edit.npz` a `patch.safetensors` se verifico como byte-exacto: aplicar cualquiera de los dos formatos sobre `base/model.safetensors` (SHA-256 `2d1176219f6091786412de40b42ff6c7670aebffa8b935ccc4841be6071db2e7`) produce 0 diferencias de bit y hashes SHA-256 identicos en los seis tensores. Los hashes completos estan en `byte_exact_report.json`.

## Capacidades

- Jugar al entorno Seaquest de MinAtar mediante una politica MLP determinista.
- Edicion de pesos sin entrenamiento: el parche demuestra que 32 entradas `float32` bastan para mejorar el retorno medio de la politica base.
- Reproducibilidad byte-exacta entre formatos `edit.npz` y `patch.safetensors`.
- Aplicacion programatica via `wspflow.apply_to_hf_model` sobre un modelo base local.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Investigacion en programacion de espacio de pesos: usar el parche como caso de estudio reproducible para validar tecnicas de edicion directa de pesos sin gradientes, comparando el retorno antes y despues sobre los mismos episodios semilla.
- Docencia en aprendizaje por refuerzo: emplear la red MLP y el parche como ejemplo minimo de politica y de edicion de parametros en un entorno de juguete con recompensa medible.
- Verificacion de pipelines de conversion de formato: el reporte byte-exacto entre `edit.npz` y `patch.safetensors` sirve como test de integracion para herramientas que manipulan `safetensors`.
- Reproduccion de experimentos: descargar el parche, aplicar `wspflow.apply_to_hf_model` sobre `base/model.safetensors` y replicar la evaluacion de 2.000 episodios retenidos para confirmar la diferencia pareada de +23,61 ± 1,21.
- Benchmarking de control de aleatoriedad: el control de edicion aleatoria del mismo tamano (diferencia de +74,82 ± 0,92 frente al original) permite calibrar la significancia de mejoras en experimentos de edicion de pesos.
- Archivado y distribucion de artefactos minimos: con 2.368 bytes, el parche es adecuado para almacenar en repositorios de artefactos pequenos o incluirlo en conjuntos de pruebas de herramientas de gestion de modelos.

## Benchmarks y rendimiento

| Metrica | Original | Editado |
|---|---:|---:|
| Retorno medio (2.000 episodios retenidos) | 52,13 | **75,74** |
| Diferencia pareada | - | **+23,61 ± 1,21** |
| Episodios mejores / peores | - | 1.260 / 606 |
| Control de edicion aleatoria del mismo tamano | 0,92 | **+74,82 ± 0,92** |

Veredicto del informe original: confirmado. Los registros completos de sesion y la metodologia estan en el informe enlazado en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible; la red es una MLP de juguete y el parche pesa 2.368 bytes, por lo que la inferencia cabe en cualquier CPU o GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de `float32` es suficiente.
- Cabe en GPU consumer: si, sin restricciones practicas.
- Opciones de despliegue: `wspflow` (aplicacion del parche) sobre un runtime de inferencia para la red base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wspbase/minatar-seaquest-policy` | no disponible (MLP de juguete) | no aplica | Retorno medio 75,74 en 2.000 episodios | CC BY 4.0 | Hugging Face |
| `Ahmedn1/wsplab-patch-minatar-seaquest` (original) | no disponible | no aplica | Retorno medio 75,74 | CC BY 4.0 | Hugging Face |
| Red base `base/model.safetensors` | no disponible | no aplica | Retorno medio 52,13 | CC BY 4.0 | Incluida en el original |

No se conocen otros modelos comparables de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso fuera del entorno Seaquest de MinAtar carece de sentido.
- El rendimiento esta medido unicamente en 2.000 episodios retenidos del entorno Seaquest de MinAtar; no hay datos de generalizacion a otros entornos ni a variaciones del juego.
- El parche modifica solo 32 entradas `float32`; la red base no se incluye en este repositorio y debe obtenerse del original o de la fuente citada.
- La evaluacion procede del informe del autor original; este espejo no aporta una reevaluacion independiente.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero la politica puede tomar decisiones suboptimas fuera de la distribucion de episodios evaluados.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion; debe citarse al autor original (Ahmed Dawod) y el articulo de referencia.
- El espejo se publica con permiso del autor, pero la responsabilidad de mantenimiento recae en el repositorio original.
- El campo de idiomas figura como no disponible y no tiene relevancia para este artefacto.

## Enlaces

- Repositorio del espejo: https://huggingface.co/wspbase/minatar-seaquest-policy
- Repositorio original: https://huggingface.co/Ahmedn1/wsplab-patch-minatar-seaquest
- Informe de evaluacion original: https://huggingface.co/Ahmedn1/wsplab-patch-minatar-seaquest/blob/5b6181a191c9ac43597c405ee94cf4f2d742fc64/evidence/report.md
- Repositorio `wsplab`: https://github.com/Ahmedn1/wsplab
- Articulo *Sparks of Weight-Space Programming*: https://rikiyat.github.io/blog/weight-space-programming/
- Organizacion WSPBase: https://huggingface.co/wspbase
