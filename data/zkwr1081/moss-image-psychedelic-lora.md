# zkwr1081/Moss-image-psychedelic-lora

## Resumen

Moss-image-psychedelic-lora es un adaptador LoRA de tipo text-to-image para la familia de modelos MOSS-Image, desarrollado por el usuario zkwr1081 y publicado en Hugging Face. Se trata de un ajuste fino ligero (adapter) sobre el modelo base OpenMOSS-Team/MOSS-Image-SFT, cuyo propósito es inyectar un estilo visual concreto: ilustración pop sicodélica con colores neón saturados, formas gráficas audaces, patrones rítmicos y fondos oscuros de alto contraste. El modelo resuelve el problema de la personalización estilística en generación de imágenes sin necesidad de reentrenar el modelo completo.

El adaptador se distribuye en formato Diffusers/PEFT (safetensors) y también en una variante reempaquetada para ComfyUI, además de una conversión GGUF para stable-diffusion.cpp. La licencia es Apache 2.0, lo que permite uso comercial. El repositorio incluye además un modelo fusionado completo (LoRA integrado a escala 1.0) de aproximadamente 25,4 GiB, pensado para quien prefiera un despliegue sin carga dinámica de adaptadores.

La relevancia actual del modelo radica en su especialización: frente a LoRAs genéricos, este adaptador está afinado para un único estilo reconocible mediante la frase disparadora `moss_psychpop_style`, lo que facilita resultados consistentes en pipelines de ilustración editorial, arte conceptual y contenido visual temático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter de bajo rango) sobre un modelo de difusion text-to-image MOSS-Image |
| Parametros totales | no disponible (el adaptador contiene 504 tensores LoRA; el modelo base no reporta cifra en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de tokens de texto) |
| Tipos de cuantizacion | no disponible en la model card; existe conversion GGUF para stable-diffusion.cpp |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Diffusers/PEFT), safetensors reempaquetado para ComfyUI, GGUF, y modelo fusionado en formato Diffusers |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado sobre el transformer del modelo de difusion MOSS-Image-SFT. La model card indica que contiene 504 tensores LoRA y que las claves siguen el espacio de nombres de Diffusers/PEFT (`transformer.layers...`), mientras que la variante para ComfyUI solo cambia el prefijo a `diffusion_model.layers...` sin alterar formas, dtypes ni valores. Esto confirma que se trata de un ajuste de pesos por adaptación de bajo rango sobre las capas del transformer, no de un reentrenamiento completo.

No se especifican en la informacion disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente a modelos de difusion). La model card tampoco detalla hiperparámetros de entrenamiento, rango del LoRA ni número de pasos. La innovación práctica destacable es la inclusión de utilidades para fusionar el adaptador a distintas escalas (`scripts/merge_moss_lora.py`) y para reconvertir las claves al espacio de nombres de ComfyUI (`scripts/convert_moss_lora_for_comfyui.py`).

## Capacidades

- Generación de imágenes text-to-image con estilo pop sicodélico: colores neón saturados, sujetos surrealistas, formas gráficas audaces y fondos oscuros de alto contraste.
- Activación de estilo mediante la frase disparadora `moss_psychpop_style` al inicio del prompt.
- Compatibilidad con el modelo base MOSS-Image-SFT (preferido para inferencia) y MOSS-Image-Base.
- Integración con Diffusers mediante el pipeline personalizado de MOSS.
- Compatibilidad con ComfyUI nativo a partir del commit `b1a247c`, usando el archivo reempaquetado y ajustando model strength a 1.0 y CLIP strength a 0.0.
- Soporte de stable-diffusion.cpp mediante la conversión GGUF del adaptador.
- Posibilidad de fusionar el LoRA a distintas escalas (por ejemplo 1.2) para generar un modelo standalone.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo, por tratarse de un modelo de generación de imágenes.

## Casos de uso

- Ilustración editorial temática: generar portadas y artwork para publicaciones de música, cultura psicodélica o ciencia ficción usando la frase disparadora para mantener coherencia visual entre piezas de una misma serie.
- Arte conceptual para videojuegos: producir referencias de escenarios surrealistas (paisajes cósmicos, criaturas neón) que sirvan de base para el equipo de arte, aprovechando la consistencia estilística del LoRA.
- Contenido para redes sociales: crear imágenes de marca con una estética reconocible y coherente en campañas, usando el modelo fusionado para despliegues sin gestión de adaptadores.
- Prototipado rápido en ComfyUI: integrar el archivo reempaquetado en flujos de trabajo nodales existentes para iterar sobre prompts y escalas de fuerza del LoRA.
- Merchandising y cartelería: generar ilustraciones para pósters de conciertos, camisetas o fundas con estética pop sicodélica, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Experimentación con despliegues ligeros: usar la conversión GGUF con stable-diffusion.cpp en entornos con recursos limitados o sin GPU dedicada de gama alta.
- Investigación en personalización estilística: servir como caso de estudio de LoRA sobre modelos de difusion MOSS, comparando la fusión a distintas escalas y el efecto en la fidelidad del estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa aproximadamente 70,93 MiB (504 tensores), por lo que su carga es ligera; el requisito real lo determina el modelo base MOSS-Image-SFT.
- El modelo fusionado completo ocupa aproximadamente 25,4 GiB, lo que exige VRAM considerable para inferencia en precisión completa.
- No se dispone de cifras oficiales de VRAM mínima para el modelo base en la informacion proporcionada; se recomienda consultar la model card de OpenMOSS-Team/MOSS-Image-SFT.
- GPU recomendadas: no disponibles en la informacion; por el tamaño del modelo fusionado, se anticipan necesidades de GPU de gama alta o profesional (no confirmado).
- Despliegue compatible con Diffusers (pipeline personalizado de MOSS), ComfyUI (commit `b1a247c` o superior) y stable-diffusion.cpp mediante GGUF.
- No se documentan cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moss-image-psychedelic-lora | LoRA sobre MOSS-Image-SFT | 504 tensores LoRA | no aplica | Apache 2.0 | Hugging Face, GGUF, ComfyUI |
| OpenMOSS-Team/MOSS-Image-SFT | Modelo base text-to-image | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| OpenMOSS-Team/MOSS-Image-Base | Modelo base text-to-image | no disponible | no aplica | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador está especializado en un único estilo; fuera de la estética pop sicodélica su utilidad es limitada y puede degradar resultados si se usa con prompts incompatibles.
- Requiere la frase disparadora `moss_psychpop_style` al inicio del prompt, incluso en el modelo fusionado; omitirla puede producir resultados inconsistentes.
- La carga del archivo raíz en ComfyUI nativo puede generar advertencias de `lora key not loaded` por diferencia de espacio de nombres; es necesario usar el archivo reempaquetado.
- El adaptador GGUF está pensado para stable-diffusion.cpp, no para el cargador nativo de LoRA de ComfyUI.
- El modelo fusionado tiene fuerza fija (escala 1.0) y un tamaño de descarga elevado (~25,4 GiB); para ajustar la intensidad hay que usar los archivos LoRA y fusionar manualmente.
- No se documentan sesgos específicos ni tasas de alucinación; como modelo generativo de imágenes, puede producir contenido no fiel al prompt o artefactos visuales.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base MOSS-Image-SFT antes de desplegar en producción.
- No se especifican idiomas soportados ni limitaciones de contexto textual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zkwr1081/Moss-image-psychedelic-lora
- Modelo base MOSS-Image-SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Modelo base MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Conversión GGUF del LoRA: https://huggingface.co/axiomofmind/Moss-image-psychedelic-lora-GGUF
- Modelo base en GGUF: https://huggingface.co/axiomofmind/Moss-Image-SFT-GGUF
