# ThalisAI/solstice-aerith-gainsborough-lora

## Resumen

Solstice Aerith Gainsborough LoRA es un adaptador LoRA de bajo rango para generación de imágenes en estilo pixel art, desarrollado por ThalisAI y publicado bajo licencia Apache 2.0. Se monta sobre el modelo base Solstice 62M Pixel Art (ThalisAI/solstice-62m-pixel-art), un modelo de difusión de 62 millones de parámetros especializado en sprites y retratos de 32×32 píxeles. El adaptador incorpora el personaje Aerith Gainsborough (Final Fantasy VII) en cinco aturaciones distintas, con proporciones de videojuego y de película, vistas frontales, traseras y retratos.

El LoRA se entrenó con 224 sprites sintéticos (incluidos 70 retratos) generados con Krea 2, más 32 sprites de validación, con rango y alpha 16 sobre capas de atención y MLP, y un 50 % de preservación previa (prior preservation) para reducir el olvido catastrófico. El entrenamiento se detuvo en el paso 1.250 de 2.000, con una pérdida de validación que bajó de 0,1673 a 0,1033.

Es relevante porque demuestra un flujo completo de adaptación de personajes sobre un modelo de difusión pequeño (62M) ejecutable en hardware modesto, con pesos en fp32 y bf16, y compatible tanto con el modo Regular como con Turbo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión text-to-image Solstice 62M |
| Parametros totales | No disponible (rango 16, alpha 16 sobre capas de atención y MLP del modelo base de 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; no hay ventana de contexto textual) |
| Tipos de cuantizacion | fp32 y bf16 (pesos del adaptador); el modelo base admite las cuantizaciones propias de su pipeline |
| Idiomas soportados | No disponible (prompts en inglés según los ejemplos de la model card) |
| Licencia | Apache 2.0 (adaptador); el personaje Aerith Gainsborough pertenece a Square Enix y la licencia no cubre derechos sobre el personaje |
| Formato de pesos | safetensors (aerith.safetensors en fp32 y aerith.bf16.safetensors en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atención y MLP del modelo base Solstice 62M Pixel Art, un modelo de difusión text-to-image de 62 millones de parámetros orientado a sprites y retratos de 32×32 píxeles. El conjunto de entrenamiento consta de 256 sprites sintéticos generados con Krea 2: 224 para entrenamiento (70 de ellos retratos) y 32 reservados para validación. Se aplicó un 50 % de preservación previa para limitar la deriva sobre prompts no relacionados con el personaje.

El entrenamiento se detuvo en el paso 1.250 de 2.000. La pérdida de validación evolucionó de 0,1673 a 0,1033. Sobre 256 sprites ordinarios sin el nombre del personaje, la pérdida cambió un +3,46 % respecto al modelo base, métrica que el autor indica como medida de deriva y no de fidelidad al personaje. El adaptador funciona tanto con el modo Regular (normal) como con Turbo del modelo base.

## Capacidades

- Generación de imágenes text-to-image en estilo pixel art a resolución nativa de 32×32 píxeles (sprites y retratos).
- Representación del personaje Aerith Gainsborough en cinco aturaciones: vestido rosa largo con chaqueta roja y bastón; vestido de noche azul claro; blusa crema con falda verde oscuro y cesta; abrigo rosa pálido con bufanda; y camiseta blanca con falda plisada rosa y sandalias.
- Soporte de proporciones diferenciadas: "game proportions" (cabeza más grande y cuerpo más corto), "film proportions" (figura más alta) y retratos sin modificador de proporciones.
- Vistas múltiples: cuerpo completo de frente, vistas traseras y retratos de cabeza y hombros en tres cuartos.
- Control mediante prompt de texto con el nombre del personaje como trigger ("Aerith Gainsborough").
- Compatibilidad con los modos Regular y Turbo del modelo base Solstice 62M.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think), al ser un modelo de difusión text-to-image.

## Casos de uso

- Generación de sprites para videojuegos indie: el adaptador produce sprites de 32×32 con vistas frontales y traseras coherentes del personaje, adecuados para hojas de sprites de un RPG 2D o prototipos de juego.
- Creación de retratos de personaje para diálogos: los 70 retratos del conjunto de entrenamiento permiten generar retratos de cabeza y hombros en tres cuartos, útiles para cajas de diálogo en juegos de rol.
- Prototipado rápido de variantes de vestuario: las cinco aturaciones documentadas permiten generar al personaje con distintos conjuntos sin reentrenar el adaptador, útil para explorar direcciones de arte antes de encargar arte final.
- Pruebas de concepto de pipelines de generación con LoRA sobre modelos pequeños: con 62M de parámetros en el modelo base, el flujo completo (carga de LoRA, prompt, seed) es ligero y sirve para validar integraciones con Pixel Art Nodes en ComfyUI.
- Evaluación de deriva en adaptadores de personaje: el adaptador publica métricas de deriva (+3,46 % de pérdida en sprites sin trigger) y comparativas con el modelo base, lo que lo hace útil como caso de estudio para investigar preservación previa en LoRA.
- Generación de material de fan art no comercial: el personaje pertenece a Square Enix y el repositorio no está afiliado ni respaldado por la compañía; su uso queda restringido a contextos que respeten los derechos del personaje.
- Integración en ComfyUI mediante el nodo LoRA de Pixel Art Nodes, para flujos de trabajo de generación por lotes con seeds fijas y prompts reutilizables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de entrenamiento: pérdida de validación de 0,1673 a 0,1033 en el paso 1.250 de 2.000, y un cambio de pérdida del +3,46 % sobre 256 sprites sin el nombre del personaje respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo base de 62M de parámetros más un LoRA de rango 16, el requisito es muy bajo y cabe en cualquier GPU consumer moderna.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño del modelo base (62M), es razonable esperar que funcione en GPUs consumer como RTX 3060, RTX 4060 o superiores, aunque el autor no publica requisitos concretos.
- Cabe en consumer GPU: sí, por el tamaño reducido del modelo base y del adaptador (repo de 0,0 GB según Hugging Face).
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes en ComfyUI; script generate.py del repositorio del modelo base con los flags --lora, --prompt, --seed y --output; pesos en fp32 o bf16 según memoria disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Aerith Gainsborough LoRA (adaptador) | LoRA rango 16 sobre base de 62M | No aplica (text-to-image) | Sin benchmarks públicos; pérdida de validación 0,1033 | Apache 2.0 (adaptador); personaje de Square Enix | Hugging Face, 0 descargas, 0 likes |
| Solstice 62M Pixel Art (modelo base) | 62M | No aplica (text-to-image) | Sin benchmarks públicos en la información disponible | No disponible en la información proporcionada | Hugging Face (ThalisAI/solstice-62m-pixel-art) |
| Krea 2 (generador usado para datos sintéticos) | No disponible | No disponible | No disponible | Licencia propia de Krea 2 (aplicable por separado) | No disponible en la información proporcionada |
| Krea-2-Pixel-Art-LoRAs (ThalisAI) | No disponible | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face (ThalisAI/Krea-2-Pixel-Art-LoRAs) |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros conocidos, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el entrenamiento usa exclusivamente sprites sintéticos generados con Krea 2, lo que puede limitar la diversidad de poses y expresiones.
- Riesgo de alucinación: al ser un modelo de difusión text-to-image, puede generar detalles inconsistentes del personaje (atuendos, proporciones, accesorios) fuera de las cinco aturaciones documentadas; la model card recomienda usar el nombre del personaje al inicio del prompt y una fuerza de LoRA de 1,0 como punto de partida.
- Limitaciones de contexto o idioma: no hay ventana de contexto textual; los prompts de ejemplo están en inglés y no se documenta soporte multilingüe. La resolución nativa es de 32×32 píxeles, insuficiente para arte de alta resolución sin reescalado.
- Restricciones de licencia para uso comercial: la licencia Apache 2.0 del adaptador no otorga derechos sobre el personaje Aerith Gainsborough, nombre o semejanza, que pertenecen a Square Enix. El repositorio no está afiliado ni respaldado por Square Enix. Deben revisarse las reglas aplicables, especialmente para uso comercial. Las licencias de Krea 2 y del pixel-art LoRA de Krea-2-Pixel-Art-LoRAs aplican por separado.
- Caveats para producción: el adaptador se entrenó hasta el paso 1.250 de 2.000 (no completado); la métrica de deriva del +3,46 % mide cambio de pérdida, no fidelidad al personaje; el repositorio tiene 0 descargas y 0 likes, sin validación comunitaria; el tamaño del repo figura como 0,0 GB en Hugging Face, lo que puede indicar que los pesos no están presentes o no se han contabilizado.
- El modelo base Solstice 62M es un modelo de 62M de parámetros, por lo que la calidad y coherencia de los sprites está acotada por esa escala.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ThalisAI/solstice-aerith-gainsborough-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Pesos fp32: https://huggingface.co/ThalisAI/solstice-aerith-gainsborough-lora/resolve/main/aerith.safetensors
- Pesos bf16: https://huggingface.co/ThalisAI/solstice-aerith-gainsborough-lora/resolve/main/aerith.bf16.safetensors
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=aerith
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Krea-2-Pixel-Art-LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Prompts de ejemplo: prompts.txt (referenciado en la model card del repositorio)
- Configuración de entrenamiento: train-config.json (referenciado en la model card del repositorio)
