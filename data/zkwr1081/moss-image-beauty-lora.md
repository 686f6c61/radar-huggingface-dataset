# zkwr1081/Moss-image-beauty-lora

## Resumen

Moss-image-beauty-lora es un adaptador LoRA de bajo rango para generacion de imagenes text-to-image, entrenado sobre el modelo base OpenMOSS-Team/MOSS-Image-SFT (con MOSS-Image-Base como padre de entrenamiento registrado). Lo desarrolla el usuario zkwr1081 y esta disenado especificamente para producir retratos y fotografia de belleza editorial: primeros planos pulidos, iluminacion suavemente direccional, detalle fino en piel y cabello, y fondos contenidos. El adaptador se activa mediante el token disparador `moss_beauty_style`, que debe colocarse al inicio del prompt.

El repositorio contiene un checkpoint principal de 2.000 pasos entrenado sobre 176 imagenes, y un checkpoint alternativo de 1.750 pasos entrenado sobre un subconjunto mas estrecho de 149 imagenes. Se distribuye en formato Diffusers/PEFT (`pytorch_lora_weights.safetensors`) y tambien en una version reempaquetada para ComfyUI nativo con las claves renombradas. El tamano del repositorio es de 0,3 GB y la licencia es Apache 2.0.

Su relevancia practica radica en que permite especializar un modelo de difusion ya ajustado (SFT) hacia un estilo fotografico concreto sin reentrenar el modelo completo: el adaptador pesa ~71 MiB en su variante ComfyUI y contiene 504 tensores LoRA, lo que lo hace muy ligero de almacenar y de cargar en memoria junto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image MOSS-Image |
| Parametros totales | no disponible (adaptador LoRA de 504 tensores, ~71 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible para el adaptador; existe conversion GGUF del LoRA y del modelo base |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Diffusers/PEFT y ComfyUI nativo); GGUF disponible en repo externo |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado sobre los bloques transformer del modelo de difusion MOSS-Image. El entrenamiento se realizo contra MOSS-Image-Base (registrado en `adapter_config.json` como padre), pero sus objetivos en el transformer son compatibles con MOSS-Image-SFT, y la combinacion SFT + LoRA produjo los mejores resultados en la evaluacion local del autor. El checkpoint principal se entreno durante 2.000 pasos sobre 176 imagenes; el alternativo, durante 1.750 pasos sobre 149 imagenes de un run posterior (`moss-beauty-v3`).

No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables de forma tipica a un LoRA de difusion). La innovacion practica es la doble distribucion de pesos: los pesos raiz usan el espacio de nombres Diffusers/PEFT (`transformer.layers...`), mientras que el fichero para ComfyUI reescribe el prefijo a `diffusion_model.layers...` conservando los mismos 504 tensores y pesos, evitando los avisos de "lora key not loaded" en el flujo nativo de ComfyUI.

## Capacidades

- Generacion de imagenes text-to-image especializadas en retratos y fotografia de belleza editorial.
- Aplicacion de un estilo fotografico coherente mediante el token disparador `moss_beauty_style`.
- Control de iluminacion suavemente direccional, detalle de piel y cabello, y fondos neutros o desenfocados.
- Compatibilidad con MOSS-Image-SFT (preferido para inferencia) y MOSS-Image-Base.
- Integracion en flujos Diffusers y en ComfyUI nativo (requiere commit `b1a247c` o superior).
- Soporte de escala LoRA ajustable (1.0 recomendado; 0.7, 0.8 y 0.9 tambien evaluados).
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento; es exclusivamente generacion de imagen.

## Casos de uso

- Retratos editoriales para publicaciones: usar el token `moss_beauty_style` al inicio del prompt con 30 pasos, guidance 3.0 y 1024x1024 para obtener primeros planos con iluminacion de estudio y piel detallada, adecuado para maquetacion de revistas o webs de moda.
- Generacion de avatares y fotos de perfil profesionales: el adaptador produce retratos neutros con fondos grises o desenfocados, utiles para fichas de equipo, CV o plataformas corporativas.
- Pruebas de concepto de campanas de belleza: generar variaciones de un mismo retrato cambiando tono de piel, peinado o prenda manteniendo el tratamiento fotografico coherente del LoRA.
- Prototipado rapido en ComfyUI: cargar `MOSS-Image-Beauty-LoRA-ComfyUI.safetensors` en `ComfyUI/models/loras/` con fuerza de modelo 1.0 y CLIP 0.0 para iterar visualmente sobre prompts sin escribir codigo.
- Integracion en pipelines Diffusers automatizados: descargar el adaptador y el modelo base via `hf_hub_download` y aplicar el LoRA con escala 1.0 dentro de un script de generacion por lotes para producir catalogos de retratos.
- Exploracion de estilos alternativos: usar el checkpoint de 1.750 pasos sobre el subconjunto de 149 imagenes cuando se busque una estetica mas estrecha y consistente que la del checkpoint principal.
- Generacion en entornos con recursos limitados: al ser un adaptador de ~71 MiB, se puede almacenar y versionar junto a distintos prompts sin duplicar el modelo base, y combinarlo con la conversion GGUF para despliegues con cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta evaluacion cualitativa local (escala 1.0 como equilibrio preferido entre tratamiento de retrato y fidelidad al prompt; 0.7, 0.8 y 0.9 tambien funcionaron bien), sin metricas numericas como FID, CLIP score o comparaciones cuantitativas.

## Requisitos de hardware

- El adaptador LoRA pesa ~71 MiB (504 tensores), por lo que su huella en VRAM es minima frente al modelo base.
- La VRAM real la determina el modelo base MOSS-Image-SFT; no se especifica en la informacion disponible la VRAM exacta por cuantizacion.
- GPU recomendadas: no disponible de forma explicita; al ser un modelo de difusion a 1024x1024, se espera que requiera GPU dedicada, aunque no se confirman modelos concretos (A100, H100, RTX 4090, etc.).
- No se confirma si cabe en GPU de consumo; la existencia de conversiones GGUF del modelo base y del LoRA sugiere viabilidad en configuraciones con cuantizacion, pero sin datos de VRAM verificados.
- Opciones de despliegue: Diffusers (flujo principal), ComfyUI nativo (commit `b1a247c` o superior) y llama.cpp/Ollama no aplican por ser modelo de imagen; GGUF via el repo `axiomofmind/Moss-image-beauty-lora-GGUF` junto a `MOSS-Image-SFT-GGUF`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con otros LoRA de retrato para modelos de difusion (por ejemplo, adaptadores de estilo para SDXL o Flux), pero no se aportan numeros verificables de rendimiento, contexto ni VRAM para establecer una comparacion rigurosa. Los unicos datos objetivos disponibles son: 504 tensores LoRA, ~71 MiB, licencia Apache 2.0, y dependencia de MOSS-Image-SFT/Base.

| Criterio | Moss-image-beauty-lora | Alternativas de retrato para difusion |
|---|---|---|
| Parametros | 504 tensores LoRA (~71 MiB) | no disponible |
| Contexto | no aplica (imagen) | no aplica (imagen) |
| Rendimiento | solo evaluacion cualitativa | no disponible |
| Licencia | Apache 2.0 | variable segun adaptador |
| Disponibilidad | Hugging Face + GGUF externo | no disponible |

## Limitaciones y advertencias

- El adaptador esta especializado en un unico estilo (retratos de belleza); fuera de ese dominio puede degradar la fidelidad al prompt o introducir el tratamiento de retrato de forma no deseada.
- Requiere el token `moss_beauty_style` al inicio del prompt; sin el, el efecto del LoRA puede no activarse correctamente.
- Los pesos raiz usan claves Diffusers/PEFT y no cargan directamente en ComfyUI nativo; es necesario usar el fichero reempaquetado para evitar avisos de claves no cargadas.
- El checkpoint principal se entreno sobre solo 176 imagenes y el alternativo sobre 149, lo que limita la diversidad y puede provocar sobreajuste a las caracteristicas del dataset (tonos de piel, encuadres y tipos de iluminacion presentes).
- No se documentan sesgos demograficos ni evaluaciones de equidad; el dataset pequeno hace probable un sesgo hacia los sujetos y estilos representados.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir anatomias, texturas de piel o detalles faciales inconsistentes, especialmente con escalas LoRA altas o prompts ambiguos.
- No se especifican idiomas soportados; los ejemplos estan en ingles, por lo que el rendimiento con prompts en castellano no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base MOSS-Image-SFT/Base antes de desplegar en produccion.
- El repositorio tiene muy poca traccion (75 descargas, 0 likes) y no hay benchmarks publicados; la validacion es unicamente cualitativa y local por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zkwr1081/Moss-image-beauty-lora
- Modelo base preferido (MOSS-Image-SFT): https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Modelo base de entrenamiento (MOSS-Image-Base): https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Conversion GGUF del LoRA: https://huggingface.co/axiomofmind/Moss-image-beauty-lora-GGUF
- Modelo base en GGUF: https://huggingface.co/axiomofmind/Moss-Image-SFT-GGUF
