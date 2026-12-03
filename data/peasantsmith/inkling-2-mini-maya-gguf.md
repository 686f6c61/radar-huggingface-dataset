# peasantsmith/Inkling-2-Mini-Maya-GGUF

## Resumen

Inkling-2-Mini-Maya-GGUF es una distribución cuantizada del modelo multimodal Inkling-2-Mini (26 070 390 272 parámetros, aproximadamente 26 B) desarrollado por Thinking Machines. La publica el usuario peasantsmith como parte del proyecto Maya, un conjunto de scripts que automatiza la descarga, verificación y despliegue del modelo en GPU propias. No se trata de un modelo nuevo, sino de un empaquetado de pesos GGUF con un esquema de cuantización mixto orientado a reducir el consumo de VRAM sin degradar la fidelidad de la generación.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de visión (pipeline `image-text-to-text`), soporte de tool calling y una ventana de contexto declarada de hasta 1 millón de tokens. La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de 26 B con visión en hardware de consumo: el archivo principal ocupa 17,6 GB y, según la model card, puede funcionar en tarjetas NVIDIA desde 8 GB manteniendo en RAM los expertos que no caben en VRAM.

La cuantización principal, `Maya-L`, conserva los expertos de las primeras 20 capas en el formato de 4 bits propio del modelo (bit a bit) y el resto en 8 bits, alcanzando un 98,5 % de coincidencia en el siguiente token respecto al modelo original en precisión completa. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y se acompaña de un codificador de visión BF16 y un *drafter* para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y torre de visión; pipeline `image-text-to-text` |
| Parametros totales | 26 070 390 272 (aproximadamente 26 B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1 000 000 de tokens (1M), según la model card |
| Tipos de cuantizacion | GGUF mixta: expertos de las primeras 20 capas en 4 bits nativos del modelo y resto en 8 bits (archivo `Maya-L`, 17,6 GB); visión en BF16; drafter en Q8_0 y BF16 |
| Idiomas soportados | no disponible (la model card no detalla idiomas; el tag `maya` hace referencia al proyecto, no a la lengua maya) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo, visión y drafter en GGUF); `mtp.safetensors` para el drafter en safetensors |

## Arquitectura y entrenamiento

La información disponible confirma que el modelo base es un transformer MoE con capacidades multimodales (texto e imagen) y una ventana de contexto de hasta 1M tokens. La model card de esta distribución no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden a la model card original de `thinkingmachines/Inkling-2-Mini`, que no se incluye en la información proporcionada.

La innovación técnica destacable en este empaquetado es la estrategia de cuantización mixta: los expertos de las primeras 20 capas se mantienen en el formato de 4 bits nativo del modelo sin recuantizar, y el resto de pesos se almacena en 8 bits. Según el autor, esto produce una coincidencia del 98,5 % en la elección del siguiente token frente al modelo en precisión completa. Además, se incluye un *drafter* (modelo especulativo) que propone los siguientes tokens y el modelo principal los verifica, acelerando la generación mediante decodificación especulativa sin alterar la salida final. El proyecto Maya incorpora también un vector de control (`refusal-direction`) para una función opcional de *ablation*.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y respuesta en formato image-text-to-text mediante la torre de visión BF16 incluida.
- Razonamiento con modo *thinking* configurable, desde desactivado hasta máximo, según la model card.
- Llamadas a herramientas (tool calling / function calling).
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos o conversaciones prolongadas.
- Decodificación especulativa mediante drafter para reducir latencia.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- **Atención al cliente automatizada:** el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 1M tokens, manteniendo el hilo de incidencias prolongadas sin truncar el historial.
- **Análisis de documentos con imágenes:** al combinar texto y visión, permite procesar informes escaneados, capturas o diagramas y responder preguntas sobre su contenido en una sola pasada.
- **Generación de código en producción:** el soporte de tool calling permite integrarlo en pipelines de CI/CD para revisión automática de parches, generación de tests o consulta de APIs internas.
- **Asistentes agénticos multi-paso:** el modo *thinking* ajustable y el tool calling lo hacen apto para flujos de razonamiento encadenado con invocación de herramientas externas.
- **Despliegue en estaciones de trabajo con GPU de consumo:** con 17,6 GB en el archivo principal y la posibilidad de mantener expertos en RAM, es viable en equipos con 8 GB de VRAM y 13 GB de RAM, útil para prototipado local sin infraestructura cloud.
- **Procesamiento por lotes de imágenes y texto:** la torre de visión BF16 permite clasificar, describir o extraer información de lotes de imágenes junto con instrucciones textuales.
- **Investigación sobre cuantización y decodificación especulativa:** el empaquetado incluye drafter y vectores de control, lo que facilita experimentos reproducibles sobre fidelidad de cuantización y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado es la coincidencia del 98,5 % en la elección del siguiente token frente al modelo en precisión completa para el archivo `Maya-L`.

## Requisitos de hardware

- **VRAM estimada:** el archivo principal `Maya-L` ocupa 17,6 GB; la torre de visión añade 0,64 GB y el drafter entre 0,40 y 0,64 GB. Con cuantizaciones más agresivas (por ejemplo, `unsloth/Inkling-2-Mini-UD-Q4_K_XL`) el consumo sería menor, aunque no se detalla en la información disponible.
- **GPU NVIDIA:** funcionamiento desde 8 GB de VRAM (V100, RTX 20 y posteriores), en Linux y Windows, manteniendo en RAM los expertos que no caben (unos 13 GB de RAM con una tarjeta de 8 GB).
- **GPU AMD:** Radeon desde 24 GB, o APU Halo, en Linux.
- **Configuración multi-GPU:** la model card indica que funciona con una o dos GPU.
- **Opciones de despliegue:** el proyecto Maya (`./maya.sh --setup --model inkling-2-mini`) automatiza descarga, verificación y configuración; el formato GGUF es compatible con llama.cpp y otros runners GGUF. La compatibilidad con vLLM, TGI u Ollama no se detalla en la información disponible.
- **Latencia y throughput:** no disponibles; la decodificación especulativa con drafter está orientada a reducir la latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Maya-GGUF (esta ficha) | ~26 B (MoE) | 1M tokens | Sí | Apache 2.0 | GGUF en Hugging Face |
| thinkingmachines/Inkling-2-Mini (original) | ~26 B (MoE) | 1M tokens | Sí | Apache 2.0 | Pesos originales en Hugging Face |
| unsloth/Inkling-2-Mini-GGUF | ~26 B (MoE) | 1M tokens | Sí (mmproj BF16) | Apache 2.0 | GGUF alternativo, base del empaquetado Maya |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **Fidelidad de cuantización:** aunque se declara un 98,5 % de coincidencia en el siguiente token, existe una desviación respecto al modelo en precisión completa que puede acumularse en generaciones largas.
- **Requisitos de memoria mixtos:** en configuraciones de 8 GB de VRAM parte de los expertos se ejecuta desde RAM, lo que puede aumentar la latencia de forma notable según el ancho de banda del sistema.
- **Idiomas:** no se especifican los idiomas soportados; conviene validar el comportamiento en castellano antes de usarlo en producción.
- **Alucinación y sesgos:** no se documentan en la información disponible; al ser un modelo conversacional de gran tamaño, persiste el riesgo habitual de afirmaciones incorrectas, especialmente con contexto muy largo.
- **Contexto de 1M tokens:** la ventana efectiva puede degradarse en los extremos; no se aportan evaluaciones de *needle-in-a-haystack*.
- **Licencia:** Apache 2.0 permite uso comercial, pero los archivos derivados (visión y drafter) provienen de conversiones de unsloth y del modelo original; conviene conservar los avisos de atribución.
- **Dependencia del proyecto Maya:** el flujo de instalación documentado está ligado a `maya.sh`; el uso con otros runners GGUF requerirá configuración manual de visión y drafter.

## Enlaces

- [peasantsmith/Inkling-2-Mini-Maya-GGUF en Hugging Face](https://huggingface.co/peasantsmith/Inkling-2-Mini-Maya-GGUF)
- [Modelo base: thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [unsloth/Inkling-2-Mini-GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)
- [Proyecto Maya en GitHub](https://github.com/mw00/project-maya)
