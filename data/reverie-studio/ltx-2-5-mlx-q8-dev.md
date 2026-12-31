# reverie-studio/ltx-2.5-mlx-q8-dev

## Resumen

ltx-2.5-mlx-q8-dev es un espejo de los pesos completos (variante dev) del modelo de generacion de video texto-a-video LTX-2.5 de Lightricks, convertidos a MLX con cuantizacion int8 para Apple Silicon. Lo publica el usuario reverie-studio replicando sin cambios el repositorio dgrauet/ltx-2.5-mlx-q8 (commit `746ca9aacb697d2c739f544d68b584214dedcc75`), para que la aplicacion de Reverie Studio pueda descargar los ficheros sin requerir cuenta de Hugging Face.

El repositorio contiene dos safetensors: el transformer completo en int8 (`transformer-dev.safetensors`) y la LoRA destilada de Lightricks en bf16 (`ltx-2.5-22b-distilled-lora-450-bf16.safetensors`). Se usa junto al paquete destilado reverie-studio/ltx-2.5-mlx-q8-distilled, cuyos VAE, codificador de texto y upscalers son identicos byte a byte a los del repositorio de dgrauet.

Su relevancia es practica: permite ejecutar el modelo completo de video LTX-2.5 en macOS sobre Apple Silicon mediante la libreria ltx-2-mlx, con pesos en formato MLX compatibles con cuantizacion int8. El repositorio pesa 29,5 GB y esta licenciado bajo LTX-2.x Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para generacion de video (conversion MLX del original de Lightricks) |
| Parametros totales | aproximadamente 22B (segun el nombre del fichero LoRA `ltx-2.5-22b-...`); recuento exacto no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 en el transformer; bf16 en la LoRA destilada |
| Idiomas soportados | no disponible (prompts en texto; no se detallan idiomas) |
| Licencia | ltx-2.x-community-license (LTX-2.x Community License Agreement, texto actualizado el 11 de noviembre de 2026) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una conversion MLX del LTX-2.5 original de Lightricks (`Lightricks/LTX-2.5`), realizada por dgrauet con la herramienta mlx-forge. El transformer se convirtio a MLX y se cuantizo a int8; el repositorio incluye ademas la LoRA destilada de Lightricks en bf16, que se emplea en las recetas dev de dos etapas y de pocos pasos. No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo etapas de RLHF o DPO, mas alla de la existencia de la destilacion mediante LoRA.

La innovacion tecnica relevante en este repositorio es la portabilidad: los pesos estan adaptados al ecosistema MLX para ejecutarse en Apple Silicon, con cuantizacion int8 que reduce la huella de memoria del transformer respecto a los pesos originales. Las variantes destilada y completa comparten VAE, codificador de texto y upscalers, de modo que el modelo completo se obtiene anadiendo los dos ficheros de este repositorio al paquete destilado.

## Capacidades

- Generacion de video a partir de texto (pipeline text-to-video), con resolucion y duracion configurables en la interfaz de linea de comandos (ejemplo de la model card: 1280x704, 121 fotogramas, 24 fps).
- Ejecucion en modo one-stage con un numero configurable de pasos (ejemplo con 30 pasos).
- Recetas de dos etapas y de pocos pasos mediante la LoRA destilada incluida.
- Integracion con la herramienta ltx-2-mlx en macOS sobre Apple Silicon.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio, razonamiento o multilingues mas alla del prompt de texto.

## Casos de uso

- Generacion local de clips de video en macOS: usar ltx-2-mlx con el paquete completo en un Mac con Apple Silicon para producir videos de 1280x704 a 24 fps sin depender de servicios en la nube.
- Creacion de prototipos de video publicitario: generar tomas cortas a partir de prompts para evaluar ideas creativas antes de una produccion mayor.
- Iteracion rapida con recetas destiladas: emplear la LoRA destilada y pocos pasos para generar borradores de video y reservar el modo one-stage de 30 pasos para las versiones finales.
- Integracion en aplicaciones de escritorio: la publicacion como espejo sin necesidad de cuenta de Hugging Face facilita que una app (como Reverie Studio) descargue los pesos automaticamente.
- Investigacion sobre difusion de video en Apple Silicon: servir como base reproducible (con SHA-256 publicados) para experimentos de cuantizacion int8 y comparativas con los pesos originales.
- Automatizacion de pipelines creativos: invocar la CLI de ltx-2-mlx desde scripts para generar variaciones de escenas con parametros de resolucion, fotogramas y fps controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma explicita; el repositorio ocupa 29,5 GB y el transformer esta en int8, por lo que se requiere un Mac con memoria unificada amplia (el dato exacto de memoria necesaria no se indica).
- GPU recomendadas: Apple Silicon (requisito del backend MLX); modelos concretos no disponibles.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente (no se especifica el minimo).
- Opciones de despliegue: ltx-2-mlx (`ltx-2-mlx generate ...`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este backend MLX).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| reverie-studio/ltx-2.5-mlx-q8-dev (este) | ~22B (segun nombre de fichero LoRA) | no disponible | LTX-2.x Community License | MLX, Apple Silicon |
| dgrauet/ltx-2.5-mlx-q8 | ~22B | no disponible | LTX-2.x Community License | MLX, Apple Silicon |
| Lightricks/LTX-2.5 | ~22B | no disponible | LTX-2.x Community License | Pesos originales de Lightricks |
| reverie-studio/ltx-2.5-mlx-q8-distilled | no disponible | no disponible | LTX-2.x Community License | MLX, variante destilada |

Comparativa de rendimiento: no disponible.

## Limitaciones y advertencias

- Licencia restrictiva: la LTX-2.x Community License Agreement incluye restricciones de uso (seccion 4 y anexo A) y una politica de uso aceptable; las entidades con ingresos anuales de 10.000.000 USD o mas necesitan una licencia de pago de Lightricks para cualquier uso distinto del no comercial (seccion 2).
- Los pesos estan modificados respecto al modelo original (convertidos a MLX y cuantizados a int8), lo que puede afectar a la fidelidad frente al original.
- No es un modelo oficial de Lightricks: el repositorio es un espejo de terceros no afiliado ni respaldado por Lightricks.
- Solo funciona en el ecosistema MLX / Apple Silicon; no es portable directamente a CUDA sin otra conversion.
- La cuantizacion int8 introduce perdida de precision frente a los pesos bf16 originales.
- Sesgos y riesgo de alucinacion visual: no se documentan en la informacion disponible; como modelo generativo de video, puede producir contenido incoherente o no fiel al prompt.
- No se especifican idiomas soportados ni limites de contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un espejo reciente (creado el 31 de diciembre de 2026).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reverie-studio/ltx-2.5-mlx-q8-dev
- Repositorio origen (dgrauet): https://huggingface.co/dgrauet/ltx-2.5-mlx-q8
- Paquete destilado relacionado: https://huggingface.co/reverie-studio/ltx-2.5-mlx-q8-distilled
- Modelo original de Lightricks: https://huggingface.co/Lightricks/LTX-2.5
- Libreria ltx-2-mlx: https://github.com/dgrauet/ltx-2-mlx
- Herramienta de conversion mlx-forge: https://github.com/dgrauet/mlx-forge
- Licencia LTX-2.x: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
- Politica de uso aceptable: https://static.lightricks.com/legal/ltx-acceptable-use-policy.pdf
