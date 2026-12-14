# Ronaldo-GOAT/transfer

## Resumen

`Ronaldo-GOAT/transfer` no es un modelo de lenguaje, sino un paquete de entrenamiento (training bundle) publicado en Hugging Face para ajustar la política robótica **pi0.5** sobre un conjunto de datos aumentado del benchmark RoboCasa. El paquete incluye el código de entrenamiento (un fork de `openpi` de Physical Intelligence adaptado a RoboCasa), dos datasets en formato GR00T-LeRobot (uno generado con aumento de datos mediante VACE y otro con aumento de acciones en simulador) y las herramientas de generación y evaluación. No contiene pesos del modelo: los pesos de inicialización de pi0.5 se descargan automáticamente desde un bucket de Google Cloud Storage.

El problema que resuelve es la escasez de datos para manipulación robótica con objetos concretos: el autor sustituye ocho objetos "hard mesh" (con malla negativa) en episodios existentes de PickPlaceCounterToCabinet mediante VACE, manteniendo estados, acciones y marcas de tiempo idénticos a los originales, y genera además un dataset de aumento de acciones con mallas SAM3D realineadas. El resultado son 256 episodios por dataset (8 objetos × 32 episodios) listos para fine-tuning completo de pi0.5 en 2× A100-80GB.

La relevancia es acotada pero clara para quien investiga en robótica de manipulación: ofrece una receta reproducible de aumento de datos visual y de acciones, con protocolo de evaluación y comprobaciones de consistencia (orden de estado/acción arm-first, decodificación de vídeo exacta al parquet). No hay información sobre arquitectura, parámetros ni contexto del modelo pi0.5 en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el bundle entrena la política pi0.5; no se describe su arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones del dataset están en inglés y nombran el objeto intercambiado) |
| Licencia | no disponible |
| Formato de pesos | no aplica: el repositorio no incluye pesos. Los pesos base (`pi05_base`) se descargan desde `gs://openpi-assets/checkpoints/pi05_base/params`; los checkpoints de entrenamiento se guardan en formato del framework openpi (JAX/Flax) |
| Tamano del repositorio | 48,4 GB |
| Formato de datos | GR00T-LeRobot (parquet + vídeo mp4 h264/yuv420p a 20 fps) |
| Hardware de entrenamiento | 2× A100-80GB, data-parallel (`fsdp_devices=1`), sin acumulación de gradientes, pico ~69 GiB/GPU |

## Arquitectura y entrenamiento

El bundle no documenta la arquitectura interna de pi0.5; lo que sí detalla es el procedimiento de entrenamiento. Se parte de los pesos `pi05_base` y se realiza un fine-tune completo (nada congelado, EMA activado) con batch 64, 30.000 pasos, LR coseno con pico 2,5e-5 decayendo a 2,5e-6, y 1.000 pasos de warmup. El tiempo estimado es de unas 31 horas para 30k pasos a batch 64 (~3,6 s/paso) y unas 16 horas a batch 32. Los checkpoints se guardan cada 2.500 pasos.

La innovación principal está en la generación de datos. El dataset VACE se construye uniendo segmentos VACE de 81 frames con stride 80 en vídeos completos por cámara, con correspondencia exacta de frames con el parquet y copia literal de acciones y estados; la instrucción pasa a nombrar el objeto sustituido. El dataset de aumento de acciones reemplaza el objeto por su malla SAM3D alineada al objeto ground-truth, con cascos CoACD a escala GT, masa GT y corrección de prioridad de contacto; la base y el brazo se reproducen y la muñeca y la pinza se re-agarran con la política pi0.5 de 60k, conservando solo episodios exitosos y base estática. Un detalle crítico documentado es el orden de modalidad: el loader de openpi ensambla el estado como `[eef_pos, eef_rot, base_pos, base_rot, gripper]` y la acción como `[eef_pos, eef_rot, gripper, base_motion, control_mode]` (arm-first), y las `norm_stats` se calcularon con ese mismo loader, por lo que `modality.json` y `norm_stats.json` deben mantenerse tal cual.

## Capacidades

- Entrenamiento reproducible de la política pi0.5 sobre RoboCasa PickPlaceCounterToCabinet con dos variantes de dataset aumentado.
- Aumento de datos visual mediante VACE con sustitución de objetos manteniendo acciones y estados byte-idénticos.
- Aumento de acciones en simulador con mallas SAM3D, cascos CoACD, masa ground-truth y re-agarre con política pi0.5.
- Configuración de entrenamiento registrada (`pi05_robocasa_target_PickPlaceCounterToCabinet_vace_negmesh` y su variante `actaug256`) lista para lanzar con `scripts/train.py`.
- Protocolo de evaluación incluido en `actaug/` y utilidades de alineación de mallas negativas en `code/robocasa_coacd/canonical_neg/`.
- Descarga automática de pesos de inicialización vía `weight_loader` (requiere internet o copia local en `~/.cache/openpi/openpi-assets/checkpoints/pi05_base/params`).
- No se documentan capacidades de generación de texto, visión general, tool calling ni agentes; es un bundle específico de robótica.

## Casos de uso

- Fine-tuning de políticas de manipulación para PickPlaceCounterToCabinet: usar la config `vace_negmesh` con el dataset de 256 episodios para adaptar pi0.5 a los ocho objetos hard mesh, aprovechando que las acciones originales se conservan intactas.
- Investigación en aumento de datos visual: emplear el pipeline VACE (`build_swap_dataset.py`) para generar variantes de objetos sobre episodios existentes sin re-simular, útil para estudiar transferencia visual a acción.
- Estudio de aumento de acciones en simulador: usar `actaug/` para regenerar trayectorias de agarre con mallas SAM3D y comparar el efecto frente al aumento puramente visual.
- Reproducción de experimentos: el bundle incluye hiperparámetros, estadísticas de normalización y protocolo de evaluación, lo que permite replicar resultados en 2× A100-80GB en aproximadamente 31 horas.
- Evaluación de robustez a objetos novedosos: los ocho objetos neg-mesh (AluminumFoil006, BlenderJug023/024, Jar025, Juice008, SyrupBottle006, teapot_7, wine_5) sirven como conjunto controlado de objetos difíciles para medir generalización.
- Integración en pipelines de investigación con GR00T: el formato LeRobot y las notas sobre reordenación de claves de `modality.json` permiten servir o evaluar el modelo a través de un loader nativo GR00T.
- Formación de nuevos investigadores en robótica: el paquete documenta la cadena completa (datos, normalización, entrenamiento, checkpoints) con comprobaciones de consistencia, lo que facilita entender los detalles prácticos de un fine-tune de política visuomotora.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento: pico de ~69 GiB/GPU, ~3,6 s/paso a batch 64 en 2× A100-80GB, ETA de ~31 h para 30k pasos (16 h a batch 32), y validación de 256 episodios contiguos con 768 vídeos cuya cuenta de decodificación coincide con la longitud del parquet.

## Requisitos de hardware

- Entrenamiento: 2× A100-80GB como mínimo documentado, data-parallel con `fsdp_devices=1`, sin acumulación de gradientes; pico ~69 GiB por GPU.
- VRAM para inferencia: no disponible.
- GPU consumer: no disponible; no se documenta que el entrenamiento quepa en GPU de consumo.
- Almacenamiento: repositorio de 48,4 GB; dataset VACE de 774 MB, dataset de aumento de acciones de ~700 MB y herramientas de ~350 MB.
- Despliegue: framework openpi (JAX) para entrenamiento; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Throughput: ~3,6 s/paso a batch 64 en la configuración indicada.
- Requisito de red: acceso a `gs://openpi-assets` en el primer arranque salvo que se coloque una copia local de los pesos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros bundles de entrenamiento o políticas comparables (parámetros, contexto, rendimiento o licencia) que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo listo para inferencia: no incluye pesos y requiere descargar `pi05_base` o disponer de una copia local.
- Licencia no especificada: no hay información sobre condiciones de uso comercial; debe consultarse el repositorio original de `openpi` y RoboCasa antes de cualquier uso en producción.
- El orden de estado y acción es arm-first y depende del loader de openpi; usar un loader nativo GR00T sin reordenar las claves de `modality.json` produce inconsistencias.
- `modality.json` y `norm_stats.json` son obligatorios y deben mantenerse tal como se distribuyen; alterarlos rompe la coherencia entre entrenamiento e inferencia.
- El alcance es una única tarea (PickPlaceCounterToCabinet) y ocho objetos concretos; no hay evidencia de generalización fuera de ese conjunto.
- El dataset VACE conserva acciones y estados originales aunque cambie el objeto visible, lo que puede introducir desajustes entre percepción y acción si la geometría del objeto sustituido difiere mucho.
- El dataset de aumento de acciones solo conserva episodios exitosos y con base estática, lo que puede sesgar la distribución hacia configuraciones fáciles.
- No hay información sobre sesgos, alucinación o cobertura multilingüe porque no es un modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación externa independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ronaldo-GOAT/transfer
- Pesos base pi0.5 (referenciados en la model card): `gs://openpi-assets/checkpoints/pi05_base/params`
- Código base openpi de Physical Intelligence: no se proporciona URL en la información disponible
- Benchmark RoboCasa: no se proporciona URL en la información disponible
- Resultado de búsqueda web no relacionado (perfil de Cristiano Ronaldo en Transfermarkt): https://www.transfermarkt.com/cristiano-ronaldo/profil/spieler/8198
