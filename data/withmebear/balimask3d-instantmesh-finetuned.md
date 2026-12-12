# Withmebear/balimask3d-instantmesh-finetuned

## Resumen

BaliMask3D InstantMesh fine-tuned es un conjunto de checkpoints derivados del modelo InstantMesh, especializado en reconstruccion 3D a partir de una unica vista (image-to-3D). Lo publica el usuario Withmebear como parte de la tesis de grado de Birhasani Raka Abiansyah, y deriva de la arquitectura InstantMesh, que combina un modelo de difusion multivista (Zero123++) con un transformer de reconstruccion de malla (basado en LRM/SparseFlex). El repositorio contiene cinco checkpoints correspondientes a cuatro escenarios experimentales (I1-I4) mas una alternativa combinada para I4.

El modelo no es un modelo de lenguaje ni un modelo fundacional generalista: es un artefacto de investigacion orientado a la reconstruccion de mallas 3D de objetos del dataset BaliMask3D (objetos culturales balineses) a partir de una sola imagen. Cada checkpoint pesa aproximadamente 1,5 GB (7,6 GB el repositorio completo) y debe cargarse con la configuracion de reconstruccion de InstantMesh y sus dependencias oficiales (Zero123++, DINO).

La relevancia es acotada: se trata de checkpoints de tesis aprobados por el autor para distribucion publica, sin licencia global asignada y sin inferencia verificada en GPU durante la publicacion. Resulta util para reproducir los experimentos de la tesis o para investigacion sobre reconstruccion monovista en dominios culturales especificos, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | InstantMesh (difusion multivista Zero123++ + transformer de reconstruccion de malla) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo image-to-3D) |
| Tipos de cuantizacion | no disponible (checkpoints en precision original .pt) |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | no disponible (autorizacion de distribucion de checkpoints derivados, sin licencia global) |
| Formato de pesos | PyTorch `.pt` (checkpoints) |
| Tamano por checkpoint | ~1,5 GB |
| Tamano del repositorio | 7,6 GB |
| Entrada | imagen unica (single-view) |
| Salida | malla 3D |

## Arquitectura y entrenamiento

Los checkpoints derivan de InstantMesh, un pipeline de reconstruccion 3D que genera seis vistas del objeto mediante el modelo de difusion Zero123++ y despues reconstruye una malla con un transformer basado en LRM que predice una representacion intermedia (triplane) y una malla con SparseFlex. El fine-tuning se realiza sobre el dataset BaliMask3D, un conjunto de objetos culturales balineses renderizados, con cuatro escenarios experimentales (I1-I4) que varian la supervision y la estrategia de entrenamiento: I1 con profundidad y normales, I2 con supervision en parametros entrenables compartidos, I3 con entrenables mas supervision adicional, e I4 con supervision consciente de topologia (topology-aware).

La seleccion de checkpoints se basa en metricas de validacion de malla (`meshval_tmd` para I4 y `meshval_score` combinado). La evaluacion usa orientacion calibrada y puede emplear alineacion con bounding box de ground-truth. No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo RLHF/DPO (no aplica en este dominio). Tampoco se detalla el numero de pasos de entrenamiento ni hiperparametros.

## Capacidades

- Reconstruccion 3D monovista: genera una malla 3D a partir de una sola imagen de un objeto.
- Generacion multivista implicita: el pipeline subyacente sintetiza vistas adicionales antes de la reconstruccion.
- Especializacion en objetos culturales balineses: fine-tuning sobre el dataset BaliMask3D.
- Variantes experimentales: cuatro escenarios (I1-I4) con distintas estrategias de supervision.
- Alternativa combinada para I4: checkpoint adicional seleccionado por `meshval_score` combinado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No soporta vision generalista ni audio; la vision se limita a la entrada de imagen para reconstruccion.

## Casos de uso

- Reproduccion de experimentos de tesis: cargar cada checkpoint con la configuracion de InstantMesh para replicar los resultados de los escenarios I1-I4 y validar las metricas reportadas en `evaluation.csv`.
- Investigacion en reconstruccion monovista: comparar las estrategias de supervision (profundidad/normales, topologia-aware) sobre un dominio acotado como objetos culturales.
- Digitalizacion de patrimonio cultural: reconstruir mallas de objetos balineses a partir de fotografias unicas para catalogacion o archivo digital, aprovechando el fine-tuning especifico del dominio.
- Benchmarking de pipelines image-to-3D: usar los checkpoints como referencia para evaluar otras tecnicas de reconstruccion en el mismo dataset.
- Docencia y formacion: ilustrar el flujo InstantMesh (Zero123++ + LRM) con checkpoints ya entrenados y un dataset publico reproducible.
- Pruebas de robustez de mallas: analizar el efecto de la supervision consciente de topologia (I4) en la calidad de malla mediante las metricas `meshval_tmd` y `meshval_score`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye `evaluation.csv` y `evaluation_summary.md` con resultados agregados preservados, pero no se proporcionan cifras concretas (PSNR, Chamfer, F-score, etc.) en la informacion accesible. Ademas, la model card indica que no se ejecuto carga ni inferencia en GPU durante la publicacion, por lo que no hay mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; cada checkpoint pesa ~1,5 GB, pero el pipeline InstantMesh completo (Zero123++, DINO, transformer de reconstruccion) requiere cargar varios modelos en memoria, por lo que se espera un consumo significativamente mayor que el tamano del checkpoint.
- GPU recomendadas: no disponible en la informacion; por el pipeline subyacente se sugiere una GPU con al menos 16-24 GB de VRAM, aunque no se confirma.
- Compatibilidad con GPU de consumo: no confirmada; probablemente viable en GPUs de gama alta con suficiente VRAM, pero sin datos verificados.
- Opciones de despliegue: carga mediante la configuracion de reconstruccion de InstantMesh y sus dependencias oficiales (Zero123++, DINO). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; no se ejecuto inferencia durante la publicacion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BaliMask3D InstantMesh fine-tuned | Image-to-3D (InstantMesh + Zero123++) | no disponible (~1,5 GB por checkpoint) | no aplica | no disponible | Hugging Face (5 checkpoints) |
| InstantMesh (original) | Image-to-3D (Zero123++ + LRM) | no disponible | no aplica | codigo abierto (ver repositorio oficial) | GitHub + Hugging Face |
| Zero123++ | Difusion multivista | no disponible | no aplica | ver repositorio oficial | GitHub + Hugging Face |
| TripoSR | Image-to-3D (transformer) | no disponible | no aplica | MIT (segun publicacion original) | GitHub + Hugging Face |

La comparativa se limita a nivel cualitativo: BaliMask3D es un fine-tuning de dominio especifico sobre InstantMesh, mientras que InstantMesh, Zero123++ y TripoSR son modelos base generalistas. No se dispone de metricas comparativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: el autor solo autoriza la distribucion de los checkpoints derivados; no se asigna licencia global y deben respetarse los avisos y terminos de los componentes upstream (InstantMesh, Zero123++, DINO).
- Uso comercial incierto: al no haber licencia clara, no se recomienda su uso en produccion comercial sin revisar los terminos upstream.
- Sin inferencia verificada: la model card indica que no se ejecuto carga ni inferencia en GPU durante la publicacion, por lo que el funcionamiento real no esta validado por el autor en el momento de publicar.
- Dependencias externas no incluidas: el repositorio excluye pesos oficiales de InstantMesh, Zero123++ y DINO, asi como codigo fuente y datos crudos; es necesario obtenerlos por separado.
- Dominio acotado: el fine-tuning se limita a objetos culturales balineses (BaliMask3D); el rendimiento fuera de ese dominio no esta caracterizado.
- Ambiguedad de checkpoints: existe un checkpoint I4 evaluado (TMD) y otro alternativo combinado; el nombre configurado en Gradio (`best_meshval_combined_I4_variation.pt`) no se localizo y no se reclama su existencia.
- Riesgo de alucinacion geometrica: como todo modelo generativo image-to-3D, puede producir geometria plausible pero incorrecta en zonas ocluidas o con poca informacion visual.
- Sin datos de sesgos, latencia ni throughput: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Withmebear/balimask3d-instantmesh-finetuned
- GitHub del proyecto: https://github.com/Birhasani/balimask3d-single-view-reconstruction
- Dataset renderizado BaliMask3D: https://huggingface.co/datasets/Withmebear/balimask3d-rendered
- Resultados de reconstruccion y post-optimizacion: https://huggingface.co/datasets/Withmebear/balimask3d-reconstruction-results
- Objetos originales BaliMask3D (Figshare): https://doi.org/10.6084/m9.figshare.28730099
- Protocolo de evaluacion: https://github.com/Birhasani/balimask3d-single-view-reconstruction/blob/main/docs/evaluation_protocols.md
- Auditoria de checkpoints: https://github.com/Birhasani/balimask3d-single-view-reconstruction/blob/main/docs/checkpoints.md
