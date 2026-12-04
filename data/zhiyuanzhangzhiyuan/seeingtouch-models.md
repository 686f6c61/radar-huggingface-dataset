# ZhiyuanZhangZhiyuan/SeeingTouch-Models

## Resumen

SeeingTouch es una coleccion de checkpoints de politicas de manipulacion robotica para tareas de contacto intensivo (insercion, ensamblaje, extraccion), desarrollada por un equipo de Purdue University, Texas A&M University y University of Georgia. El modelo resuelve el problema de dotar de percepcion tactil a politicas puramente visuales sin anadir sensores adicionales al espacio de observacion: la senal tactil de un sensor DM-Tac se representa como un mapa de contacto que se muestra en una pantalla LED RGB de 13x9 integrada en la pinza, visible por la camara de muneca. De este modo, la politica solo consume imagenes RGB.

Cada politica combina un codificador visual ResNet-18 (preentrenado en ImageNet, con FrozenBatchNorm) que procesa las imagenes frontal y de muneca, con un Transformer de flow matching que predice chunks de 50 pasos de posiciones articulares, de los cuales se ejecutan 30. La variante SeeingTouch-WAM anade, solo durante el entrenamiento, un modelo de mundo latente que predice caracteristicas visuales futuras alineadas con un VAE maestro de DM-Tac congelado; en inferencia el coste es identico a la variante base.

Se publican 12 politicas especificas de tarea (seis tareas, dos variantes cada una) mas cuatro VAE maestros de DM-Tac necesarios unicamente para reentrenar SeeingTouch-WAM. Los pesos se distribuyen en safetensors y en el .pt original, con hashes SHA-256 publicados y verificacion de equivalencia entre formatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (ImageNet, FrozenBatchNorm) para vision + Transformer de flow matching para accion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; historial de observaciones no cuantificado en la model card) |
| Tipos de cuantizacion | no disponible (exportaciones en safetensors y .pt sin cuantizar) |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (recomendado) y .pt (PyTorch original) |

## Arquitectura y entrenamiento

La politica SeeingTouch (`vision_led`) recibe imagenes RGB frontal y de muneca, las codifica con una ResNet-18 preentrenada en ImageNet con FrozenBatchNorm, y un Transformer de flow matching genera chunks de 50 pasos de posiciones articulares. En cada llamada se ejecutan 30 pasos con 10 pasos de Euler partiendo de ruido cero. La senal tactil no entra como modalidad separada: el mapa de contacto del sensor DM-Tac se renderiza en una pantalla LED RGB de 13x9 en la pinza, de modo que la camara de muneca la captura como imagen.

La variante SeeingTouch-WAM mantiene exactamente la misma red desplegada, pero durante el entrenamiento anade un modelo de mundo latente que predice caracteristicas visuales futuras, alineado con un VAE maestro de DM-Tac congelado mediante tres terminos de perdida (L_pred, L_align, L_tac). Estos modulos auxiliares no forman parte de los ficheros de politica liberados porque son exclusivos de entrenamiento; el coste de inferencia es identico al de SeeingTouch. Los VAE maestros se publican aparte (dmtac_vae_peg, dmtac_vae_clip, dmtac_vae_plug, dmtac_vae_usb) y solo son necesarios para reentrenar la variante WAM. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO, aunque el dataset asociado es ZhiyuanZhangZhiyuan/SeeingTouch.

## Capacidades

- Generacion de acciones de manipulacion robotica: predice chunks de 50 pasos de posiciones articulares, ejecutando 30 por llamada.
- Percepcion visuotactil indirecta: infiere contacto y fuerza a partir del mapa DM-Tac renderizado en la pantalla LED de la pinza, capturado por la camara de muneca.
- Politicas especificas de tarea para seis escenarios: insercion de pasador en agujero, insercion de adaptador de corriente de tres clavijas, extraccion de clip elastico, ensamblaje de engranajes, insercion de enchufe de dos clavijas e insercion de USB.
- Generalizacion entre sensores: los experimentos cross-sensor del paper reutilizan los mismos checkpoints SeeingTouch-WAM sin fine-tuning.
- Aprendizaje por imitacion con flow matching, adecuado para tareas de contacto rico donde la senal visual sola es ambigua.
- No dispone de tool calling, razonamiento multi-paso simbolico, capacidades multilingues ni modos de pensamiento: es una politica de robotica, no un modelo de lenguaje.

## Casos de uso

- Insercion de precision en linea de montaje: la politica `peg/vision_led_wam` alcanza un 90 % de exito en insercion de pasador en agujero; se usaria para tareas de ensamblaje donde la tolerancia es estrecha y la senal tactil importa.
- Ensamblaje de engranajes: `gear/vision_led_wam` logra un 85 % de exito; adecuado para cadenas de montaje de componentes mecanicos donde el alineamiento fino requiere realimentacion de contacto.
- Extraccion de clips elasticos: `clip/vision_led_wam` alcanza un 90 %; util en tareas de desmontaje o manipulacion de piezas flexibles donde la fuerza aplicada debe controlarse.
- Insercion de conectores electricos: `plug/vision_led_wam` obtiene un 70 % en enchufe de dos clavijas y `adapter/vision_led_wam` un 50 % en adaptador de tres clavijas; aplicable a pruebas automatizadas de conectores en fabricacion electronica.
- Investigacion en percepcion visuotactil: los checkpoints permiten reproducir los experimentos del paper y comparar politicas con y sin modelo de mundo latente sobre el mismo setup robotico.
- Reentrenamiento de variantes WAM: los VAE maestros publicados (`dmtac_vae_peg`, `dmtac_vae_clip`, `dmtac_vae_plug`, `dmtac_vae_usb`) permiten reentrenar SeeingTouch-WAM en nuevas tareas sin partir de cero.
- Evaluacion cross-sensor: reutilizar los checkpoints WAM sin fine-tuning para probar robustez frente a cambios de sensor tactil en el gripper.

## Benchmarks y rendimiento

Resultados de exito en robot real del paper (20 ensayos por tarea y metodo, setup de los autores; no garantizan el mismo rendimiento en otro hardware):

| Tarea | SeeingTouch (%) | SeeingTouch-WAM (%) |
|---|---|---|
| Peg-in-Hole Insertion | 75 | 90 |
| Three-Prong Power Adapter Insertion | 30 | 50 |
| Elastic Clip Removal | 70 | 90 |
| Gear Assembly | 75 | 85 |
| Two-Prong Power Plug Insertion | 30 | 70 |
| USB Insertion | 35 | 25 |

La variante WAM mejora a la base en cinco de las seis tareas; la excepcion es la insercion de USB, donde baja de 35 % a 25 %. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repo completo ocupa 1,5 GB e incluye 12 politicas mas 4 VAE maestros, por lo que cada checkpoint individual es de decenas o pocos cientos de MB.
- GPU recomendadas: no especificadas por los autores; al tratarse de una ResNet-18 mas un Transformer de accion de pequeno tamano, es previsible que quepa en GPUs de consumo, aunque no se confirma en la informacion disponible.
- Cabe en GPU de consumo: probable pero no confirmado; no hay requisitos publicados.
- Opciones de despliegue: instalacion via `pip install "git+https://github.com/ZhangZhiyuanZhang/SeeingTouch.git"` y descarga con `hf download`; el runtime de inferencia es `ResNetFMRuntime` del paquete `seeingtouch.inference.runtime`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La politica ejecuta 10 pasos de Euler por llamada y 30 de los 50 pasos predichos, pero no se publican tiempos.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (parametros, contexto, rendimiento, licencia ni disponibilidad de alternativas como Diffusion Policy, ACT o pi0). Se indica "no disponible".

## Limitaciones y advertencias

- Los porcentajes de exito se obtuvieron con el setup robotico de los autores y no garantizan el mismo rendimiento en otro hardware.
- Rendimiento bajo en tareas de insercion fina: 25-35 % en USB y 30-50 % en adaptador de tres clavijas, lo que limita su uso en produccion sin validacion previa.
- La variante WAM empeora respecto a la base en insercion de USB (25 % frente a 35 %), por lo que la eleccion de variante debe hacerse por tarea.
- Dependencia de la pantalla LED de 13x9 y del sensor DM-Tac: la senal tactil solo existe a traves de ese montaje fisico concreto; cambiar el gripper o el sensor invalida la premisa.
- Los VAE maestros son solo para entrenamiento; no se pueden usar para desplegar la variante WAM por si solos.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no se detallan condiciones adicionales ni patentes asociadas.
- No hay informacion sobre sesgos, alucinacion (no aplica a un modelo de acciones) ni limitaciones de contexto o idioma.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; sin arXiv publicado aun ("coming soon"), lo que limita la verificacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ZhiyuanZhangZhiyuan/SeeingTouch-Models
- Dataset: https://huggingface.co/datasets/ZhiyuanZhangZhiyuan/SeeingTouch
- Pagina del proyecto: https://seeingtouch.github.io/
- Codigo: https://github.com/ZhangZhiyuanZhang/SeeingTouch
- Manifiesto de checkpoints: https://github.com/ZhangZhiyuanZhang/SeeingTouch/blob/main/release/checkpoint_manifest.json
- Configuracion de metodos: https://github.com/ZhangZhiyuanZhang/SeeingTouch/blob/main/configs/paper_methods.json
- arXiv: pendiente de publicacion ("coming soon")
