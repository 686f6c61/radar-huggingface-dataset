# utkucoban/NanoDiffuser-iOS

## Resumen

NanoDiffuser-iOS es un modelo de generación de imágenes a partir de texto (text-to-image) empaquetado específicamente para su ejecución local en dispositivos iPhone. Lo desarrolla el usuario utkucoban y deriva de IDKiro/sdxs-512-dreamshaper, un modelo de difusión de una sola etapa (SDXS) destilado para generar imágenes de 512x512 píxeles con muy pocos pasos de inferencia. El modelo base es utkucoban/NanoDiffuser, del que esta variante es una exportación cuantizada a ONNX.

La relevancia de esta ficha no está en la calidad de generación sino en el formato de despliegue: el autor publica los pesos en ONNX con cuantización de 8 bits en las capas matriciales (MatMulNBits de ONNX Runtime, nivel de precisión 4) y cómputo en FP32 en el resto, de modo que el proveedor de CPU de ONNX Runtime puede ejecutarlo en cualquier iPhone desde el 6s en adelante. El repositorio incluye además versiones de 4 y 8 bits con cómputo FP32 en el nivel superior y una versión de 16 bits en el subdirectorio `hq/`, correspondientes a lanzamientos anteriores de la aplicación.

Con 1.854.243.840 parámetros (aproximadamente 1,85 mil millones) y un tamaño de repositorio de 10,6 GB, se trata de un modelo de difusión de escala media optimizado para inferencia en el borde. La información disponible no detalla la longitud de contexto textual ni los idiomas soportados; la model card se centra exclusivamente en el empaquetado y la distribución de los ficheros para iOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image (base: SDXS, derivado de IDKiro/sdxs-512-dreamshaper); pesos exportados a ONNX |
| Parametros totales | 1.854.243.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en capas matriciales (MatMulNBits, accuracy level 4) con computo FP32; versiones de 4 y 8 bits con computo FP32; 16 bits en `hq/` |
| Idiomas soportados | no disponible |
| Licencia | CreativeML Open RAIL++-M (openrail++), con restricciones de uso del Anexo A |
| Formato de pesos | ONNX (repo de 10,6 GB); el modelo base tambien se distribuye en GGUF y CoreML segun los tags |

## Arquitectura y entrenamiento

La arquitectura subyacente es un modelo de difusión para generación de imágenes condicionada por texto, en la línea de SDXS (Stable Diffusion XS), que emplea destilación para reducir drásticamente el número de pasos de muestreo necesarios y generar imágenes de 512x512 con un coste computacional bajo. No se dispone de información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; estos detalles corresponden al modelo original IDKiro/sdxs-512-dreamshaper, no descritos aquí.

La innovación técnica documentada no está en el entrenamiento sino en la cadena de exportación y cuantización: los pesos se convierten a ONNX y las capas matriciales se cuantizan a 8 bits mediante MatMulNBits de ONNX Runtime con nivel de precisión 4, mientras el resto de capas permanece en FP32. Esta combinación permite que el proveedor de CPU de ONNX Runtime ejecute el modelo en hardware iPhone antiguo (desde el 6s). La aplicación descarga los ficheros desde un commit fijado y verifica cada uno con SHA-256 antes de usarlo; la inferencia se realiza íntegramente en el teléfono sin envío de datos a servidores.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (text-to-image) a resolución 512x512.
- Ejecución local en dispositivo (on-device) en iPhone, sin conexión a servicios externos.
- Inferencia con pocos pasos de muestreo gracias a la destilación del modelo base SDXS.
- Distribución en múltiples variantes de cuantización (4 bits, 8 bits, 16 bits) para adaptarse a distintos presupuestos de memoria y calidad.
- Verificación de integridad de los pesos mediante SHA-256 en el momento de la descarga.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue en infraestructura de Hugging Face.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo thinking.

## Casos de uso

- Generación de imágenes offline en aplicaciones iOS: el modelo se integra en una app que descarga los pesos en el primer arranque y genera imágenes en el propio teléfono, sin depender de red ni de APIs externas, lo que resulta adecuado por su formato ONNX y su cuantización a 8 bits.
- Prototipado de funciones creativas en apps móviles: desarrolladores que quieran añadir generación de ilustraciones o avatares a una aplicación iPhone pueden usar la variante `int8/` para minimizar el tamaño de descarga y el consumo de memoria.
- Privacidad por diseño: al ejecutarse localmente y no enviar datos, encaja en escenarios donde el prompt del usuario no debe salir del dispositivo (por ejemplo, aplicaciones de salud, educación o contenido personal).
- Evaluación de modelos de difusión en el borde: investigadores que estudien el rendimiento de SDXS cuantizado en CPUs móviles pueden usar este repositorio como referencia reproducible con verificación SHA-256.
- Generación de imágenes de 512x512 para maquetas y wireframes: la resolución fija y el bajo coste de inferencia lo hacen útil para generar placeholders visuales en herramientas de diseño.
- Demostraciones y pruebas de concepto en dispositivos de gama baja: la compatibilidad declarada desde el iPhone 6s permite validar flujos de generación de imágenes en hardware antiguo sin GPU dedicada.
- Distribución de contenido empaquetado para apps: el esquema de ficheros por variante (nivel superior, `int8/`, `hq/`) facilita versionar y servir distintos niveles de calidad según el dispositivo del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo declara ejecución en CPU de iPhone desde el 6s con la variante `int8/`, lo que implica un consumo de memoria moderado pero no cuantificado en la documentación.
- GPU recomendadas: no se especifican; el diseño apunta a CPU móvil mediante el proveedor de CPU de ONNX Runtime. Para escritorio no hay recomendaciones publicadas.
- Compatibilidad con GPU de consumo: no documentada. El foco del repositorio es iOS, no tarjetas gráficas de escritorio.
- Opciones de despliegue: ONNX Runtime (proveedor de CPU) en iOS; el tag `endpoints_compatible` sugiere despliegue en infraestructura de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de difusión de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoDiffuser-iOS (este) | 1,85 mil millones | 512x512 | ONNX cuantizado (4/8/16 bits) | CreativeML Open RAIL++-M | Hugging Face, app iOS |
| IDKiro/sdxs-512-dreamshaper (modelo origen) | no disponible en la informacion | 512x512 | pesos originales (no ONNX) | no disponible en la informacion | Hugging Face |
| utkucoban/NanoDiffuser (modelo base) | no disponible en la informacion | 512x512 | ONNX, GGUF, CoreML | openrail++ | Hugging Face |

La comparación con alternativas de la misma categoría (por ejemplo, otros modelos de difusión destilados para móvil) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La documentación no describe sesgos conocidos del modelo; al derivar de SDXS y en última instancia de Stable Diffusion, es razonable esperar los sesgos habituales de los datasets de imágenes web, pero no se confirma en la información disponible.
- Riesgo de alucinación visual y de generación de contenido inexacto o incoherente con el prompt, especialmente con cuantizaciones agresivas de 4 bits.
- Resolución fija de 512x512; no se documenta soporte de otras resoluciones ni de image-to-image.
- Idiomas soportados no disponibles; no se puede garantizar un comportamiento multilingüe en los prompts.
- La licencia CreativeML Open RAIL++-M incluye restricciones de uso basadas en el Anexo A; es imprescindible revisarlas antes de un uso comercial o de distribución.
- El modelo está empaquetado para iOS y ONNX Runtime; no se garantiza su funcionamiento en otros runtimes sin conversión adicional.
- El repositorio ocupa 10,6 GB, lo que condiciona la descarga inicial y el almacenamiento en el dispositivo.
- No se documentan métricas de calidad, latencia ni consumo energético, lo que dificulta una evaluación de producción sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/utkucoban/NanoDiffuser-iOS
- Modelo base: https://huggingface.co/utkucoban/NanoDiffuser
- Modelo de origen: https://huggingface.co/IDKiro/sdxs-512-dreamshaper
- Politica de privacidad de la app: https://huggingface.co/utkucoban/NanoDiffuser-iOS/blob/main/PRIVACY.md
- Licencia del modelo: https://huggingface.co/utkucoban/NanoDiffuser-iOS/blob/main/MODEL_LICENSE.md
