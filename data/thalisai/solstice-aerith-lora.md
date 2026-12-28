# ThalisAI/solstice-aerith-lora

## Resumen

Solstice Aerith LoRA es un adaptador de bajo rango (LoRA) para generación de imágenes de texto a imagen, publicado por ThalisAI sobre su modelo base Solstice 62M orientado a pixel art. El adaptador añade la capacidad de generar sprites y retratos en pixel art de 32×32 del personaje Aerith Gainsborough (Final Fantasy VII) en cinco conjuntos de ropa distintos, con vistas de cuerpo entero y retratos.

El modelo resuelve un problema de personalización: incorporar un personaje concreto y controlable (proporciones, vestuario, ángulo) a un generador de pixel art pequeño (62M de parámetros), sin necesidad de un modelo de difusión de gran escala. Es relevante ahora porque demuestra que adaptadores LoRA de bajo rango sobre modelos compactos pueden ofrecer control fino de personaje con un coste de entrenamiento y de inferencia muy reducido, y porque el autor publica detalles completos de entrenamiento, evaluación de deriva (drift) y comparativas frente al modelo base.

El repositorio ocupa aproximadamente 0,1 GB e incluye pesos en fp32 y bf16 en formato safetensors, con licencia Apache 2.0 en los pesos del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base de difusión Solstice 62M; rango 16 en entrenamiento, reducido a rango 6 en la versión final |
| Parametros totales | No disponible (el modelo base tiene 62M; los pesos del adaptador se distribuyen en ficheros fp32 y bf16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de texto a imagen) |
| Tipos de cuantizacion | Pesos en fp32 y bf16; no se documentan cuantizaciones adicionales |
| Idiomas soportados | No disponible (las indicaciones de texto están en inglés) |
| Licencia | Apache 2.0 en los pesos del adaptador (los derechos sobre el personaje no se conceden) |
| Formato de pesos | safetensors (aerith.safetensors en fp32 y aerith.bf16.safetensors en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre las capas de atención y MLP del modelo base Solstice 62M Pixel Art. Se entrenó con rango y alfa 16, con un 50 % de preservación previa (*prior preservation*) usando sprites ordinarios generados por el modelo base 1.0 sin el nombre del personaje. El optimizador fue AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento y después constante), tamaño de lote 16 y aumento de datos por espejo. Tras el entrenamiento, los pesos se redujeron a rango 6 con el comando `reduce` del entrenador de la versión de publicación.

Los datos de entrenamiento son sprites sintéticos de Krea 2, con aproximadamente un octavo reservado para validación. La versión 1.0 (d62-1224) usó datos v3, en los que los retratos sin boca se sustituyeron por redibujados con boca. El entrenamiento completó 5.000 de 5.000 pasos; la pérdida de validación pasó de 0,1615 a 0,0960 (mínimo de 0,0938 en el paso 4.750). Sobre 156 sprites ordinarios retenidos generados por el modelo base 1.0 sin el nombre, la pérdida cambió un +0,3 % respecto al base, lo que mide deriva y no semejanza. Existe además una versión beta (d62-1211) en el paso 1.250 de 2.000, con su configuración en el subdirectorio correspondiente.

## Capacidades

- Generación de sprites de pixel art de 32×32 y retratos del personaje Aerith Gainsborough.
- Control de cinco conjuntos de ropa: vestido rosa largo con cazadora roja y bastón, vestido azul claro de noche, blusa crema con falda verde oscuro y cesta, abrigo rosa pálido de invierno con bufanda, y camiseta blanca sin mangas con falda plisada rosa pálido.
- Control de proporciones mediante indicaciones textuales: `game proportions` (cabeza más grande y cuerpo más corto), `film proportions` (figura más alta) o ninguna para retratos.
- Vistas controlables: cuerpo entero de pie, vista frontal, vista trasera, vista de tres cuartos y retrato de cabeza y hombros.
- Compatibilidad con los modos Regular (normal) y Turbo del modelo base, con fuerza de LoRA recomendada de 1.0 y el nombre `Aerith Gainsborough` al inicio de la indicación.
- Integración mediante el nodo LoRA de Pixel Art Nodes para ComfyUI o mediante `generate.py` del repositorio del modelo base.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Generación de hojas de personaje para videojuegos independientes: el adaptador produce vistas consistentes de un mismo personaje en cinco conjuntos de ropa y varios ángulos, útiles como material de referencia para sprites y retratos en juegos con estética de 32×32.
- Prototipado rápido de sprites para aventuras gráficas o RPG: permite iterar sobre vestuario y proporciones con indicaciones de texto y semillas fijas, sin reentrenar el modelo.
- Creación de retratos para diálogos: las indicaciones de retrato de cabeza y hombros generan avatares coherentes con el cuerpo entero, lo que facilita mantener la identidad visual entre escenas.
- Evaluación de adaptadores LoRA en investigación: el repositorio documenta configuración de entrenamiento, pérdida de validación y medición de deriva, lo que lo convierte en un caso reproducible para estudiar personalización de modelos de difusión pequeños.
- Automatización de pipelines de assets con ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar la generación con otros nodos para producir lotes de sprites con semillas y indicaciones predefinidas.
- Generación de material de referencia para animación o fan art: las vistas traseras y de tres cuartos sirven como guía para animadores que dibujan fotogramas adicionales.
- Pruebas comparativas entre modelos base: las imágenes de comparación con y sin el nombre del personaje permiten medir cuánto afecta el adaptador a indicaciones no relacionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (tipo MMLU, HumanEval o similares) en la información disponible. El autor reporta métricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion (inicio → final) | 0,1615 → 0,0960 |
| Perdida de validacion minima | 0,0938 (paso 4.750) |
| Pasos completados | 5.000 de 5.000 |
| Deriva en 156 sprites retenidos sin el nombre | +0,3 % respecto al modelo base |
| Rango de entrenamiento → rango de publicacion | 16 → 6 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo base de 62M de parámetros, el requisito dominante es el del modelo base, y el adaptador añade una huella mínima (el repositorio completo ocupa unos 0,1 GB).
- GPU recomendadas: no disponible; un modelo base de 62M de parámetros puede ejecutarse en GPU de consumo, aunque el autor no especifica modelos concretos (A100, H100, RTX 4090 u otros).
- Cabe en GPU de consumo: previsiblemente sí, por el tamaño del modelo base, pero no se documentan requisitos mínimos.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes para ComfyUI, o el script `generate.py` del repositorio del modelo base con la opción `--lora`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Aerith LoRA (este) | LoRA sobre modelo de difusion de pixel art | Base de 62M; adaptador de rango 6 | No aplica | Apache 2.0 (pesos del adaptador) | Hugging Face, repo de 0,1 GB |
| Solstice 62M Pixel Art (modelo base) | Modelo de difusion de pixel art | 62M | No aplica | No disponible en la informacion | Hugging Face (ThalisAI) |
| Krea 2 Pixel Art LoRAs | LoRA sobre Krea 2 | No disponible | No aplica | No disponible en la informacion | Hugging Face (ThalisAI) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El personaje Aerith Gainsborough pertenece a Square Enix; el repositorio no está afiliado ni respaldado por Square Enix, y la licencia Apache 2.0 de los pesos del adaptador no concede derechos sobre el personaje, el nombre ni la imagen. Debe revisarse la normativa aplicable, especialmente para uso comercial.
- Todos los sprites de entrenamiento son sintéticos; no se incluyen fotogramas de juego ni imágenes con derechos de autor.
- El adaptador puede afectar a indicaciones no relacionadas con el personaje: el autor documenta que, sin el nombre, ciertos prompts cambian ligeramente (por ejemplo, un caballero gana adornos dorados o un músico recibe un objeto marrón).
- Los resultados de evaluación miden deriva respecto al modelo base, no semejanza con el personaje; no hay métricas objetivas de fidelidad.
- La versión beta (d62-1211) está incompleta (paso 1.250 de 2.000) y puede presentar menor calidad.
- Las indicaciones de texto están documentadas en inglés; no se especifican idiomas soportados.
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta planificar despliegues en producción.
- El uso de nombres de personajes con derechos de autor puede implicar restricciones adicionales según la jurisdicción y la plataforma de publicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-aerith-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Pesos fp32: https://huggingface.co/ThalisAI/solstice-aerith-gainsborough-lora/resolve/main/aerith.safetensors
- Pesos bf16: https://huggingface.co/ThalisAI/solstice-aerith-gainsborough-lora/resolve/main/aerith.bf16.safetensors
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=aerith
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de pixel art para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRAs de Krea 2 Pixel Art: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
