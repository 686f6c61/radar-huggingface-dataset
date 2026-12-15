# wangyunf/AURORAL-Nostalgia-v1.3

## Resumen

AURORAL Nostalgia v1.3 es un LoRA de estilo cinematografico disenado para el modelo base Krea 2 (variante Turbo), desarrollado por el usuario wangyunf (Civitai: @qingjiubenqing). No es un modelo de lenguaje ni un modelo fundacional, sino un adaptador de bajo rango que modifica el comportamiento estetico del generador de imagenes Krea 2 para producir resultados con una estetica "nostalgica" y cinematografica coherente.

La version 1.3 corrige defectos reportados en versiones anteriores, concretamente artefactos en la estructura y detalles del vestuario, y el problema conocido como "cara yin-yang" (iluminacion facial desigual con una mitad de la cara en sombra). El autor senala que este ultimo problema proviene principalmente del modelo base Krea 2 y que el LoRA lo mitiga, no lo elimina por completo.

El repositorio de Hugging Face, a fecha de la informacion disponible, no contiene archivos de pesos: solo incluye la model card. El acceso temprano se gestiona a traves de Civitai (2500 Buzz hasta el 22 de diciembre de 2026), y los pesos se subiran al repositorio el 23 de diciembre de 2026 en cuatro niveles de rango (r128, r64, r32 y r16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Krea 2 Turbo |
| Parametros totales | no disponible (depende del rango; ver tabla de niveles) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | no disponible; el modelo base se usa en formato nvfp4 (`krea2_turbo_nvfp4`) |
| Idiomas soportados | no disponible (prompts en texto; la model card esta en chino e ingles) |
| Licencia | other (permite uso comercial de imagenes, derivados y fusiones; prohibe revender o redistribuir los archivos del modelo) |
| Formato de pesos | no disponible en el repositorio; se subiran cuatro archivos de 872 MB, 436 MB, 218 MB y 109 MB |

Niveles de archivo anunciados (subida prevista el 2026-12-23):

| Nivel | Tamano | Uso recomendado |
|---|---:|---|
| r128 | 872 MB | Pesos completos; imagenes grandes y primeros planos |
| r64 | 436 MB | Uso diario recomendado; mitad de tamano |
| r32 | 218 MB | Nivel ligero; poca VRAM o procesamiento por lotes |
| r16 | 109 MB | Nivel minimo; borradores o VRAM muy limitada |

## Arquitectura y entrenamiento

Se trata de un LoRA (Low-Rank Adaptation) aplicado sobre Krea 2 Turbo. El LoRA se carga mediante el nodo `LoraLoaderModelOnly` con `strength_model = 1.0` (rango de ajuste fino entre 1.0 y 1.5). El pipeline completo indicado por el autor emplea el modelo base `krea2_turbo_nvfp4`, el codificador de texto `qwen3vl_4b` (con `type=krea2`) y el VAE `qwen_image_vae`.

Los parametros de muestreo recomendados son: sampler euler, scheduler simple, 10 pasos, CFG 1.0, lado corto de 1024 pixeles y prompt negativo vacio. El autor indica que los prompts deben redactarse como parrafos largos en seis secciones y que no es necesario escribir una palabra de activacion (trigger word) para obtener el efecto del LoRA.

No se dispone de informacion sobre el conjunto de datos de entrenamiento, el numero de imagenes, el numero de pasos ni la composicion del dataset. La model card solo documenta los cambios entre versiones: correccion de artefactos de vestuario, mitigacion de la iluminacion facial desigual y mejora general de limpieza y orden de la imagen.

## Capacidades

- Generacion de imagenes con estetica cinematografica y nostalgica sobre el modelo base Krea 2 Turbo.
- Control de estilo mediante LoRA con fuerza ajustable (`strength_model` entre 1.0 y 1.5).
- Mejora de la coherencia en el vestuario y en la iluminacion facial respecto a versiones anteriores (v1.0, v1.1, v1.2).
- Funciona sin palabra de activacion: el estilo se aplica de forma implicita al cargar el LoRA.
- Compatible con prompts largos estructurados en seis secciones.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling, agentes ni vision. Es exclusivamente un adaptador de generacion de imagen.
- No se documentan capacidades multilingues especificas mas alla de que la model card esta en chino e ingles.

## Casos de uso

- Produccion de ilustraciones con estetica cinematografica: el LoRA se aplica sobre Krea 2 Turbo con 10 pasos y CFG 1.0, lo que permite generar imagenes de 1024 pixeles de lado corto en un numero reducido de pasos, adecuado para flujos de trabajo iterativos.
- Retratos y primeros planos: el nivel r128 (872 MB) esta pensado para imagenes grandes y primeros planos, donde la correccion de la iluminacion facial de la v1.3 resulta mas relevante.
- Generacion por lotes con recursos limitados: el nivel r32 (218 MB) o r16 (109 MB) permite ejecutar el LoRA en GPU con poca VRAM o en pipelines de generacion masiva.
- Encargos comerciales e ilustracion por encargo: la licencia permite renders comerciales, derivados, fusiones y entrega por encargo, lo que habilita su uso en trabajos de cliente.
- Creacion de variantes de estilo mediante fusion de modelos: la licencia autoriza explicitamente la fusion y modificacion del modelo, util para construir variantes propias del estilo.
- Borradores rapidos y exploracion de composicion: con el nivel r16 y 10 pasos de muestreo se pueden generar bocetos para validar composicion antes de producir la imagen final con r128.
- Integracion en flujos ComfyUI: el uso documentado con `LoraLoaderModelOnly`, `krea2_turbo_nvfp4`, `qwen3vl_4b` y `qwen_image_vae` encaja directamente en grafos de ComfyUI para automatizar la generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un LoRA de estilo para generacion de imagen, no aplican metricas habituales de modelos de lenguaje (MMLU, HumanEval, GSM8K). La model card no incluye evaluaciones cuantitativas de calidad, FID, CLIP score ni comparativas numericas con otras versiones.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Depende del modelo base Krea 2 Turbo en formato nvfp4, del codificador de texto `qwen3vl_4b` y del VAE `qwen_image_vae`, no solo del LoRA.
- El autor segmenta los niveles por VRAM: r128 para maxima calidad, r64 para uso diario, r32 para poca VRAM o lotes, y r16 para VRAM muy limitada o borradores.
- GPU recomendadas: no disponible. La model card no especifica GPU concretas (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no disponible; el nivel r16 y r32 estan orientados a entornos con poca VRAM, pero no se indica un modelo de GPU concreto.
- Opciones de despliegue: ComfyUI, segun el flujo documentado (`LoraLoaderModelOnly`, sampler euler, scheduler simple, 10 pasos, CFG 1.0). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible. Solo se indica que el muestreo recomendado es de 10 pasos, lo que reduce el coste frente a configuraciones de mas pasos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros LoRA de estilo para Krea 2 ni metricas comparativas con alternativas. Las unicas referencias son las versiones anteriores del propio modelo (v1.0, v1.1 y v1.2), documentadas en el repositorio de GitHub del autor, sin datos cuantitativos de comparacion.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos a fecha de la informacion disponible; solo la model card. Los archivos se subiran el 23 de diciembre de 2026.
- Hasta el 22 de diciembre de 2026 el acceso es de pago en Civitai (2500 Buzz). La disponibilidad gratuita comienza el 23 de diciembre de 2026.
- La licencia es "other": permite uso comercial de imagenes, derivados, fusiones y encargos, pero prohibe revender o redistribuir los archivos del modelo. Es necesario revisar los terminos completos antes de uso en produccion.
- El problema de iluminacion facial desigual ("cara yin-yang") proviene principalmente del modelo base Krea 2; la v1.3 lo mitiga, pero el autor no afirma que lo elimine por completo.
- Solo debe cargarse un archivo de LoRA; el autor advierte explicitamente de no apilar varios niveles.
- La fuerza del LoRA debe mantenerse en torno a 1.0 (rango 1.0-1.5); valores fuera de ese rango no estan documentados.
- No se dispone de informacion sobre sesgos, tasas de alucinacion (no aplica a generacion de imagen en el sentido habitual), limitaciones de idioma ni comportamiento con prompts fuera del formato de seis secciones recomendado.
- Al ser un LoRA de estilo, su comportamiento esta ligado a la version concreta del modelo base Krea 2 Turbo y del codificador `qwen3vl_4b`; cambios en el modelo base pueden alterar los resultados.
- El autor recomienda prompt negativo vacio y CFG 1.0; desviarse de estos ajustes puede degradar la calidad sin documentacion al respecto.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/wangyunf/AURORAL-Nostalgia-v1.3
- Civitai (acceso temprano y version gratuita desde el 23-12-2026): https://civitai.com/models/3001800?modelVersionId=3518667
- Tienda independiente del autor (支付宝 / 微信支付): https://auroral.wsells.com/
- Perfil del autor en Civitai: https://civitai.com/user/qingjiubenqing
- Repositorio GitHub con versiones anteriores (v1.0, v1.1, v1.2): https://github.com/AURORAL793/AURORAL-Nostalgia
- Tutorial en Bilibili: https://www.bilibili.com/video/BV15zk9zeEpU/
- Enlace de Xiaohongshu: https://xhslink.com/o/4DNdcv0H70L
- Contacto del autor: QQ / correo 1907927628@qq.com
