# sameerkharel/3D-RepairCritic-2B-v3.0-Active

## Resumen

3D-RepairCritic-2B-v3.0-Active es un adaptador LoRA de tipo vision-language, desarrollado por Sameer Kharel, que actua como critico automatico de defectos en escenas 3D generadas o manipuladas en Blender. Se construye sobre el modelo base sameerkharel/3D-RepairCritic-2B-RSI (etiquetado como Qwen3.5 de 2B parametros en la model card) y amplia el catalogo anterior hasta 14 clases universales de defectos: estructura, cinematica, fisica, rigging de personajes y renderizado/topologia.

El modelo recibe una imagen (una hoja de contactos 3x2 con vistas V1 y V2 en los instantes t0, t50 y t100) y devuelve un veredicto JSON con las clases de defecto detectadas. Su novedad principal es el modo de percepcion activa: en lugar de una unica pasada visual, puede emitir macros de zoom (`zoom_in`) para inspeccionar partes pequenas, como un asa de 2,6 cm, antes de dar el veredicto final. Adicionalmente soporta un modo con telemetria completa procedente de una sonda de Blender 5.2.

Es relevante porque automatiza la verificacion de calidad en pipelines de generacion 3D: segun la model card, con telemetria completa alcanza un 100,0% de Macro-F1 sobre 100 escenas no vistas, y en modo solo imagen un 84,0%, lo que permite usarlo como filtro de control de calidad sin intervencion humana en flujos de Blender.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language sobre base Qwen3.5 2B, adaptada con LoRA (SFT, bf16) |
| Parametros totales | Aproximadamente 2.000 millones (base de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; el repo companion v2.0 ofrece GGUF para 0.8B/2B/4B; el ejemplo de inferencia usa `load_in_4bit=False` |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, tamano de repo 0,2 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (libreria `peft`) montado sobre el checkpoint base sameerkharel/3D-RepairCritic-2B-RSI. La pipeline declarada es `image-text-to-text`, con un formato de entrada imagen + texto conversacional. El entrenamiento se realizo mediante SFT en precision bf16 con LoRA sobre una GPU NVIDIA L4, segun declara el autor.

Los datos de entrenamiento provienen de tres conjuntos: 300 escenas Omni-3D con trayectorias de zoom activo, 180 escenas de replay procedentes de la version v2.0 y conjuntos especificos de mallas reales y telas. La innovacion tecnica central es la percepcion activa en dos turnos: el modelo puede solicitar `zoom_in` sobre una region concreta antes de emitir el veredicto. El autor indica que una pasada posterior de RLVR con Vision-GSPO esta planificada para v3.1, destinada a equilibrar las falsas alarmas en modo imagen y la calibracion del disparo de `zoom_in`.

## Capacidades

- Deteccion de 14 clases de defectos 3D en las categorias estructura, cinematica, fisica, rigging y renderizado/topologia.
- Clases especificas: `structure.floating_object`, `structure.mesh_interpenetration`, `structure.part_rotation`, `structure.detached_part`, `kinematics.reversed_motion`, `kinematics.joint_axis_error`, `kinematics.joint_anchor_offset`, `physics.instability_topple`, `physics.cloth_instability`, `rigging.inverted_joint_bend`, `rigging.foot_penetration`, `rigging.detached_limb`, `rendering.inverted_normals`, `rendering.z_fighting`.
- Percepcion activa con macro de zoom (`zoom_in`) para inspeccionar partes de pequeno tamano.
- Modo con telemetria completa (sonda de Blender 5.2) y modo solo imagen sin telemetria.
- Salida estructurada en JSON con veredicto final.
- Conversacion de un turno o multi-turno (hasta dos turnos de zoom segun la model card).
- Soporte de "etiquetas think" desactivable mediante `enable_thinking=False` en el chat template.
- Idioma: ingles unicamente.
- No se reportan capacidades de generacion de imagen, audio ni tool calling generico.

## Casos de uso

- Control de calidad en pipelines de generacion 3D con Blender: ejecutar el modelo sobre hojas de contactos 3x2 tras cada render para detectar piezas flotantes, penetraciones y normales invertidas antes de publicar el asset.
- Validacion de animaciones de personajes: detectar flexiones de rodilla invertidas, pies atravesando el suelo o extremidades desconectadas en secuencias de t0 a t100.
- Verificacion de shaders y topologia: identificar z-fighting y normales invertidas mediante el modo solo imagen o con telemetria de la sonda de Blender 5.2.
- Simulacion fisica y telas: identificar inestabilidades de tela y vuelcos de objetos en escenas fisicamente inconsistentes.
- Auditoria de habitaciones con muchos objetos: localizar objetos flotantes o mal colocados en escenas con clutter, donde el modo de zoom permite revisar detalles pequenos.
- Generacion asistida con 3D-SceneCoder: actuar como critico de bucle cerrado con el generador coevolucionado sameerkharel/3D-SceneCoder-2B-Blender52 para regenerar escenas defectuosas.
- Filtro academico o de dataset: etiquetar grandes lotes de escenas 3D recopiladas para construir datasets curados con las 14 etiquetas.

## Benchmarks y rendimiento

Evaluacion sobre 100 escenas Omni-3D no vistas:

| Modo de evaluacion (n = 100) | Macro-F1 global | F1 subset duro | Falsas alarmas en limpio |
|---|---|---|---|
| Solo imagen (1 turno directo, sin telemetria) | 84,0% | 83,3% | 31,2% |
| Telemetria completa (sonda Blender 5.2) | 100,0% | 100,0% | 0,0% |

Recall por clase (n = 100):

| Clase | Solo imagen | Telemetria completa |
|---|---|---|
| `rigging.inverted_joint_bend` | 100,0% | 100,0% |
| `rigging.detached_limb` | 100,0% | 100,0% |
| `rendering.inverted_normals` | 100,0% | 100,0% |
| `structure.detached_part` (asa de 2,6 cm) | 100,0% | 100,0% |
| `rendering.z_fighting` | 90,0% | 100,0% |
| `structure.floating_object` (habitacion con clutter) | 80,0% | 100,0% |
| `rigging.foot_penetration` | 63,6% | 100,0% |

El informe completo esta en `v3_active_eval_report.json` en el repositorio del modelo. No hay resultados publicados de MMLU, HumanEval, GSM8K u otros benchmarks de proposito general.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5-6 GB en bf16 para un modelo de 2B con pesos completos; el ejemplo oficial usa `load_in_4bit=False`, por lo que no se muestra cuantizacion en 4 bits para este adaptador.
- GPU recomendadas: el autor entreno en NVIDIA L4 (24 GB); cualquier GPU con 8 GB o mas puede ejecutar inferencia en bf16.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; en modelos de 8 GB conviene evaluar el margen de memoria del stack de vision.
- Opciones de despliegue: el repositorio usa la libreria Unsloth (`FastVisionModel`) con `peft`; no se documenta compatibilidad con vLLM, TGI ni llama.cpp para este adaptador concreto. La familia v2.0 si ofrece GGUF para 0.8B/2B/4B.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3D-RepairCritic-2B-v3.0-Active | ~2B | No disponible | 84,0% Macro-F1 solo imagen; 100,0% con telemetria (n=100) | Apache-2.0 | Hugging Face, adaptador LoRA |
| 3D-RepairCritic-2B-RSI (base) | ~2B | No disponible | No disponible | Apache-2.0 | Hugging Face |
| 3D-RepairCritic v2.0 (0.8B/2B/4B) | 0.8B, 2B, 4B | No disponible | No disponible | Apache-2.0 | Hugging Face, GGUF incluido |
| 3D-SceneCoder-2B-Blender52 | ~2B | No disponible | No disponible | No disponible | Hugging Face, generador companion |

No se identifican benchmarks publicados de otros criticos 3D con taxonomia de 14 clases para comparar directamente.

## Limitaciones y advertencias

- Falsas alarmas del 31,2% en modo solo imagen sobre escenas limpias: no apto como verificador binario sin telemetria ni revision humana.
- Recall de `rigging.foot_penetration` en modo solo imagen del 63,6%: requiere la sonda de telemetria de Blender 5.2 para alcanzar cobertura completa.
- El autor reconoce que falta un pase de RLVR con Vision-GSPO para calibrar el disparo de `zoom_in` y reducir falsas alarmas.
- Solo soporta ingles; no hay soporte multilingue declarado.
- La arquitectura exacta del modelo base Qwen3.5 de 2B no esta documentada en esta ficha y la longitud de contexto no se indica.
- Depende de la herramienta externa 3D-SceneCoder y de la sonda de Blender 5.2 para alcanzar los resultados del 100%; sin ese entorno el desempeno cae drasticamente.
- Licencia Apache-2.0: permite uso comercial, pero no hay declaracion del autor sobre terminos del modelo base subyacente (verificar la licencia de sameerkharel/3D-RepairCritic-2B-RSI).
- Repositorio con 0 descargas y 1 like en el momento de la redaccion: ecosistema experimental, sin validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/sameerkharel/3D-RepairCritic-2B-v3.0-Active
- Modelo base: https://huggingface.co/sameerkharel/3D-RepairCritic-2B-RSI
- Datasets: https://huggingface.co/datasets/sameerkharel/3D-RepairCritic-Omni3D-Active-Dataset, https://huggingface.co/datasets/sameerkharel/3D-RepairCritic-RealMesh-Cloth-Dataset, https://huggingface.co/datasets/sameerkharel/3D-RepairCritic-Dataset
- Companion generador: https://huggingface.co/sameerkharel/3D-SceneCoder-2B-Blender52
- Perfil del autor: https://huggingface.co/sameerkharel
- Informe de evaluacion: https://huggingface.co/sameerkharel/3D-RepairCritic-2B-v3.0-Active/blob/main/v3_active_eval_report.json
