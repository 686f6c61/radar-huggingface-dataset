# wdashidsdfd/Modality-G-Schur-Pi05

## Resumen

Modality-G-Schur-Pi05 es un artefacto de investigacion publicado por el usuario wdashidsdfd que empaqueta una variante comprimida del modelo vision-language-action (VLA) pi0.5, denominada Bal12-K4 (12 capas, flujo de 4 pasos, aproximadamente 4,2 GB), junto con un conjunto de parches precalculados que implementan una tecnica de tolerancia a fallos de sensores basada en el complemento de Schur. El objetivo declarado es permitir que un VLA de robotica siga operando cuando una camara falla (negro total, oclusion, ruido, desalineacion de posicion) sin reentrenar ni hacer retropropagacion, aplicando una correccion en espacio latente de forma casi instantanea.

La propuesta tecnica se apoya en un calculo en coma flotante de doble precision (Float64) del complemento de Schur sobre las representaciones multimodales, con un envoltorio de punteros reversible que permite montar y desmontar el parche en menos de 0,1 ms y revertir a un estado identico al original (delta = 0,0). El autor reporta resultados de exito en bucle cerrado fisico sobre los cuatro conjuntos de LIBERO (spatial, object, goal y libero_10), comparando contra el modelo sin defensa, contra baselines de enmascaramiento de imagen y contra ajuste fino con LoRA.

Es relevante ahora porque aborda un problema practico poco tratado en la literatura VLA: la robustez ante fallos de sensor en tiempo de despliegue, sin coste de reentrenamiento. No obstante, se trata de un repositorio con cero descargas y cero likes, sin publicacion revisada por pares asociada, por lo que sus cifras deben tratarse como resultados autoinformados por el autor y pendientes de replicacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en pi0.5 (vision-language-action), variante comprimida Bal12-K4 de 12 capas con flujo de 4 pasos; parches de tolerancia a fallos mediante complemento de Schur |
| Parametros totales | no disponible (el autor solo indica tamano en disco: ~4,2 GB para Bal12-K4) |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones de inferencia) |
| Idiomas soportados | no disponible (modelo de robotica; el texto de instrucciones se procesa con el tokenizador PaliGemma, pero no se declaran idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo) y .pt (parches precalculados de PyTorch) |

## Arquitectura y entrenamiento

El modelo base es pi0.5, un VLA que combina un codificador visual y de lenguaje (tokenizador PaliGemma, `google/paligemma-3b-pt-224`) con una politica de accion basada en flow matching de 4 pasos. La variante empaquetada, Bal12-K4, reduce la profundidad a 12 capas y se distribuye comprimida junto con preprocesador y posprocesador de politica en formato safetensors. El repositorio incluye tambien referencias a la version oficial de 18 capas de pi0.5, sobre la que se aplican algunos de los parches.

La innovacion principal no esta en el entrenamiento del VLA, sino en el mecanismo de correccion en inferencia: se calcula un complemento de Schur en Float64 sobre las modalidades disponibles para reconstruir de forma cerrada la contribucion de la modalidad danada, con una variante analitica (VP-Schur) y una cascada por capas (hasta 13 relevos) mas una extension multi-escala (MS-Patch-GSchur). El autor afirma explicitamente que no hay retropropagacion ni trayectorias de entrenamiento con fallos: los parches se ajustan en forma cerrada a partir de un conjunto de calibracion normal. No se documentan en la informacion disponible el numero de tokens de entrenamiento del VLA base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Control robotico visuomotor en tareas de manipulacion de LIBERO (spatial, object, goal y libero_10).
- Tolerancia a fallos de sensor en tiempo de inferencia: negro total de camara de muneca, negro total de camara principal, oclusion central al 50 %, manchas y desviacion de color fuera de distribucion.
- Conmutacion en caliente (hot-swap) de parches con latencia reportada inferior a 0,1 ms y rollback reversible con delta = 0,0.
- Deteccion no supervisada de fallos mediante un watchdog descrito en el repositorio.
- Control ciego de un solo brazo cuando la camara principal falla.
- Adaptacion a cambios de configuracion fisica: pinza nueva con inversion 5x y montaje mano-ojo invertido 180 grados.
- Manejo conjunto de fallos multimodales (por ejemplo, camara de muneca con ruido mas deriva de pose 6D).
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Despliegue de manipulacion robotica en produccion con camaras propensas a fallos: el parche `bal12k4_wrist_blackout_m64.pt` se monta en menos de 0,1 ms cuando el watchdog detecta negro en la camara de muneca, manteniendo el bucle de control sin reiniciar el modelo.
- Recuperacion tras desconexion intermitente de sensor: el escenario de fallo dinamico en el intervalo [40,140) con reconexion posterior usa el mismo parche y reporta 89,5 % de exito frente al 16 % sin defensa, adecuado para robots con cableado expuesto a vibracion.
- Operacion con oclusion parcial de la camara principal: el parche `bal12k4_main_occlude50_mspatch.pt` corrige la representacion cuando un operario o un objeto tapa el centro de la vista, con 88,5 % reportado en LIBERO.
- Reutilizacion de una politica entrenada con una pinza concreta en un efector nuevo: el parche `bal12k4_cross_emb_gripper_rot180.pt` compensa la inversion y el montaje invertido sin reentrenar, util en laboratorios que cambian de hardware con frecuencia.
- Investigacion en tolerancia a fallos para VLA: el repositorio incluye inyectores deterministas de fallos (`fault_injectors.py`) y scripts de evaluacion, lo que permite reproducir y comparar metodos de robustez sobre LIBERO.
- Validacion de robustez antes de un despliegue real: el script `eval_dynamic_failover.py` permite medir la tasa de exito bajo fallos inyectados y el coste de conmutacion antes de llevar la politica a un robot fisico.
- Sustitucion de ajuste fino con LoRA cuando no hay presupuesto de entrenamiento: el autor compara su metodo cerrado contra LoRA y LoRA destilado, lo que sirve como referencia para decidir si merece la pena el coste de reentrenamiento.

## Benchmarks y rendimiento

Resultados autoinformados por el autor en bucle cerrado fisico sobre LIBERO (MuJoCo, `MUJOCO_GL=egl`, 40 tareas, seed 42). No hay verificacion independiente disponible.

| Escenario | Modelo base | Sin defensa | Mejor baseline cero-entrenamiento | Modality-G-Schur | Mejora |
|---|---|---|---|---|---|
| Fallo dinamico [40,140) con reconexion | Bal12-K4 | 16,00 % | 43,00 % | 89,50 % | +73,5 pp |
| Camara de muneca en negro | Bal12-K4 | 0,00 % | 4,50-7,00 % | 70,50 % (M=256) / 69,50 % (M=64) | +63,5 pp |
| Camara de muneca en negro (400 episodios) | Bal12-K4 | 0,00 % | 4,50 % | 63,50 % | +56,5 pp |
| Camara de muneca en negro | pi0.5 oficial 18L | 0,00 % | 12,00 % | 58,00 % | +46,0 pp |
| Camara principal en negro | Bal12-K4 | 17,00 % | 19,50 % | 79,50 % | +60,0 pp |
| Camara principal en negro | pi0.5 oficial 18L | no disponible | no disponible | 76,50 % | no disponible |
| Oclusion central 50 % | pi0.5 oficial 18L | 61,50 % | no disponible | 93,50 % | +32,0 pp |
| Oclusion central 50 % | Bal12-K4 | 33,00 % | no disponible | 88,50 % | +55,5 pp |
| Mancha fuerte mas desviacion de color OOD | Bal12-K4 | 27,00 % | no disponible | 84,50 % | +57,5 pp |
| Pinza nueva 5x invertida y mano-ojo a 180 grados | Bal12-K4 | 3,50 % | no disponible | 62,00 % | +58,5 pp |
| Muneca con ruido mas deriva de pose 6D | Bal12-K4 | 2,50 % | no disponible | 64,50 % | +62,0 pp |

Latencia de conmutacion reportada: entre 0,042 ms y 0,077 ms segun el parche, con rollback entre 0,042 ms y 0,077 ms. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que el modelo es de robotica y no de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el peso del modelo Bal12-K4 ocupa aproximadamente 4,2 GB en disco, por lo que en precision nativa (probablemente bf16/fp32) la VRAM requerida sera superior a esa cifra; el autor no la documenta.
- GPU recomendadas: no disponible; el autor solo exige una GPU NVIDIA con CUDA 12.x y soporte EGL para MuJoCo.
- Cabe en GPU de consumo: probablemente si en tarjetas con 8-16 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090), pero es una estimacion a partir del tamano del checkpoint, no un dato confirmado.
- Opciones de despliegue: el repositorio esta disenado para LeRobot con soporte pi05, LIBERO y MuJoCo; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un VLA de robotica.
- Latencia y throughput: el autor reporta latencias de conmutacion de parche inferiores a 0,1 ms medidas con `torch.cuda.Event`; no se documenta la latencia por paso de control ni el throughput de inferencia del VLA.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Modality-G-Schur-Pi05 (Bal12-K4) | VLA pi0.5 comprimido con parches de tolerancia a fallos | no disponible (checkpoint ~4,2 GB) | no disponible | 89,5 % en fallo dinamico; 70,5 % en negro de muneca (autoinformado) | Apache 2.0 | Hugging Face, 0 descargas |
| pi0.5 oficial 18L | VLA | no disponible | no disponible | 58,0 % en negro de muneca con parche; 93,5 % en oclusion 50 % (autoinformado) | no disponible en esta ficha | Referenciado por el autor |
| Baseline de enmascaramiento de imagen | Defensa simple sobre el mismo VLA | no aplica | no aplica | 4,5-43 % segun escenario | no aplica | Implementado en el repositorio |
| Ajuste fino con LoRA / Distill-LoRA | Reentrenamiento ligero sobre el mismo VLA | no disponible | no disponible | 24,5-36,5 % en negro de muneca | no aplica | Implementado en el repositorio |

No se dispone de comparacion con otros VLA publicos (por ejemplo OpenVLA o RDT) en la informacion proporcionada.

## Limitaciones y advertencias

- Todos los resultados son autoinformados por el autor; no hay publicacion revisada por pares, replicacion independiente ni descargas que permitan inferir validacion externa.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que reduce la confianza en la reproducibilidad.
- Los parches estan especializados por escenario de fallo y por variante de modelo (Bal12-K4 frente a pi0.5 18L oficial); aplicar un parche a un modelo distinto al previsto puede degradar el rendimiento.
- El metodo requiere un conjunto de calibracion normal y un watchdog para detectar el fallo; no se documenta el comportamiento ante fallos no contemplados (por ejemplo, camaras que devuelven imagenes validas pero incorrectas).
- Las cifras de exito se miden en simulacion MuJoCo/LIBERO, no en un robot fisico real; la transferencia al mundo real no esta demostrada.
- No se documentan sesgos, comportamiento multilingue ni riesgos de alucinacion textual, dado que el modelo es de accion robotica y no de generacion de lenguaje.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un artefacto de investigacion sin garantias, su uso en produccion requiere validacion propia.
- El modelo depende de la version de LeRobot con soporte pi05 y de LIBERO; cambios de version pueden romper la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wdashidsdfd/Modality-G-Schur-Pi05
- Video de demostracion: https://huggingface.co/wdashidsdfd/Modality-G-Schur-Pi05/resolve/main/demo/modality_gschur_demo.mp4
- Repositorio de LeRobot (dependencia declarada): no disponible en la informacion proporcionada
- Repositorio de LIBERO (dependencia declarada): no disponible en la informacion proporcionada
- Tokenizador PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224
- Paper o blog tecnico asociado: no disponible en la informacion proporcionada
