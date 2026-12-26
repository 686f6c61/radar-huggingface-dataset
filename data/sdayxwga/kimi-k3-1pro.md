# Sdayxwga/Kimi-K3.1pro

## Resumen

Kimi K3.1 Pro es un modelo multimodal nativo de pesos abiertos y orientado a uso agente, desarrollado por Moonshot AI (Kimi). Se construye como un ajuste posterior de Kimi K3 mediante reinforcement learning conjunto a gran escala sobre cientos de dominios, y es el primer modelo de la serie K3.1. La model card lo presenta como su modelo "de clase 3T" mas capaz hasta la fecha.

Arquitectonicamente es un transformer Mixture-of-Experts de 2,8 billones de parametros totales con 104B parametros activos, 93 capas (una densa) y una ventana de contexto de 1 millon de tokens. Combina 69 capas de atencion KDA con 24 capas Gated DSA, lo que le permite sostener contextos muy largos con seleccion dispersa de tokens (top-K de 2048 en los indices DSA). El soporte multimodal (pipeline image-text-to-text) y las mejoras destacadas en codigo, creacion 3D, investigacion financiera y precision factologica lo sitúan como candidato para cargas agénticas de largo horizonte.

La relevancia practica es notable, pero tambien lo es la advertencia: el repositorio de Hugging Face consultado es una publicacion de terceros (`Sdayxwga/Kimi-K3.1pro`) con 0 descargas y 0 likes, sin datos verificados de parametros ni de licencia en el ambito de Hugging Face. Cualquier evaluacion en produccion debe partir de los pesos oficiales de Moonshot AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal nativo; 69 capas KDA + 24 capas Gated DSA, 1 capa densa |
| Parametros totales | 2,8T (2,8 billones) |
| Parametros activos | 104B |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | 8-bit (tag `8-bit`), `compressed-tensors`; no disponible el detalle de esquemas adicionales |
| Idiomas soportados | no disponible |
| Licencia | "other", con `license_name: kimi-k3.1-pro` (licencia propia de Moonshot AI) |
| Formato de pesos | safetensors (con `compressed-tensors`), cargable con `transformers` y `custom_code` |

Datos arquitectonicos adicionales proporcionados por la model card:

| Parametro | Valor |
|---|---|
| Capas totales | 93 (1 densa) |
| Dimension oculta de atencion | 7168 |
| Cabezas de atencion | 96 |
| Dimension de cabeza de indice DSA | 128 |
| Cabezas de indice DSA | 32 |
| DSA Index Top-K | 2048 |
| Dimension latente MoE | 3584 |
| Dimension oculta MoE por experto | 3072 |
| Numero de expertos | 896 |
| Expertos seleccionados por token | 16 |
| Expertos compartidos | 2 |
| Tamano de vocabulario | 160K |
| Tamano del repo consultado | 1561,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer MoE profundo con 93 capas, de las cuales solo una es densa. La composicion de atencion es hibrida: 69 capas usan KDA (mecanismo de atencion lineal/estado) y 24 capas usan Gated DSA, una atencion dispersa con indices de top-K igual a 2048 sobre 32 cabezas de indice de dimension 128. Este diseno busca reducir el coste cuadratico en contextos de un millon de tokens manteniendo recuperacion selectiva de informacion. La capa MoE opera en un espacio latente de 3584 dimensiones con 896 expertos de dimension 3072, seleccionando 16 expertos por token mas 2 expertos compartidos, con un vocabulario de 160K tokens.

El entrenamiento consiste en un ajuste posterior desde Kimi K3 con reinforcement learning conjunto a gran escala a traves de cientos de dominios downstream. La model card no detalla el numero de tokens de preentrenamiento, la composicion del dataset, ni si se emplearon tecnicas concretas como DPO o RLHF adicionales. Tampoco se documenta en la informacion disponible el pipeline de vision (codificador de imagen, resolucion, numero de tokens visuales por imagen) pese a que el pipeline declarado es `image-text-to-text`.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es `image-text-to-text`, por lo que admite entradas de imagen y texto en conversacion.
- Contexto largo de 1.000.000 de tokens, adecuado para documentos extensos, repositorios completos y sesiones agénticas prolongadas.
- Codigo: la model card menciona mejoras sustanciales en tareas de programacion.
- Creacion 3D: mejora destacada explicitamente en la documentacion.
- Investigacion financiera: dominio de mejora especifico citado por el autor.
- Precision factologica: mejora citada en la model card.
- Capacidades agénticas: el modelo se describe como "agente" y el entrenamiento cubre cientos de dominios downstream, lo que indica soporte de razonamiento multi-paso.
- Tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos de codigo: con un millon de tokens de contexto se puede cargar un monorepo o un conjunto de ficheros de gran tamano y pedir refactorizaciones, auditorias de seguridad o generacion de tests sin trocear el contexto a mano.
- Sesiones agénticas largas: pipelines de agentes que ejecutan decenas de pasos (buscar, leer, editar, ejecutar) sobre muchas herramientas se benefician de no perder estado por el limite de contexto.
- Investigacion de mercado y analisis financiero: la model card cita mejoras especificas en investigacion financiera; encaja en tareas de extraccion de datos de informes anuales, comparacion de cuentas y redaccion de resumenes con citas.
- Generacion de codigo en produccion: su capacidad de codigo y el formato de pesos `safetensors` con `transformers` permiten integrarlo en pipelines de CI/CD para revision de cambios o generacion de parches, siempre que el hardware lo permita.
- Pipelines de creacion 3D asistida: la mejora citada en 3D sugiere uso en generacion o edicion de activos 3D a partir de descripciones e imagenes.
- Atencion al cliente con contexto extendido: conversaciones multi-turno apoyadas en bases documentales muy grandes, con historial íntegro y politica completa del cliente en contexto.
- Analisis de imagenes y documentos tecnicos: al ser multimodal nativo, admite diagramas, capturas y paginas escaneadas junto a texto, con salida conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara mejoras en codigo, 3D, investigacion financiera y precision factologica, pero no incluye cifras, configuraciones de evaluacion ni comparaciones con modelos concretos en el texto consultado.

## Requisitos de hardware

- VRAM estimada: el repo consultado ocupa 1561,4 GB y la model card no publica cifras de pesos por cuantizacion. Dado el tamano total (2,8T parametros), una inferencia en BF16 exigiria del orden de varios terabytes de memoria; no hay dato oficial publicado, por lo que no se puede dar una cifra verificada.
- En el tag `8-bit` y `compressed-tensors` se distribuye una variante cuantizada, pero el tamano exacto de cada checkpoint no esta disponible en la informacion proporcionada.
- GPU recomendadas: no disponible. No es razonable asumir despliegue en una unica GPU consumer; el modelo esta pensado para clusters multi-nodo.
- Cabeza en GPU consumer: no disponible, y por el volumen del repositorio es muy improbable en configuraciones de una sola GPU de gama alta.
- Opciones de despliegue: Hugging Face `transformers` con `custom_code` y `compressed-tensors`; tambien hay API gestionada de Moonshot AI (`platform.kimi.ai`). Compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta documentada en la informacion proporcionada. El tag `endpoints_compatible` sugiere compatibilidad con los endpoints gestionados de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no contiene datos de modelos comparables (ni cifras de rendimiento de terceros con las que contrastar parametros, contexto y licencia).

## Limitaciones y advertencias

- Repositorio de terceros: el ID `Sdayxwga/Kimi-K3.1pro` no pertenece a la organizacion oficial `moonshotai`. Tiene 0 descargas, 0 likes y fue creado y actualizado en el mismo instante (2026-12-26T02:45:49Z), sin historial de validacion. Riesgo relevante de copia no oficial o de pesos manipulados; para produccion hay que usar el repositorio oficial de Moonshot AI.
- Licencia: `license: other` con nombre `kimi-k3.1-pro`. Al ser una licencia propia y no estandar (no es Apache-2.0 ni MIT), hay que leer el texto completo en el repositorio oficial antes de cualquier uso comercial; las condiciones de atribucion y restricciones no aparecen en la informacion disponible.
- Parametros no verificados: la nota de la propia pagina advierte que el recuento de parametros no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM.
- Idiomas soportados: no disponible, lo que impide asumir cobertura de castellano sin evaluacion propia.
- Riesgo de alucinacion: la model card reivindica mejoras en precision factologica, pero no publica tasas de error; conviene validar en dominios sensibles (finanzas, legal) con verificacion posterior.
- Modo de razonamiento y etiquetas think: no disponible en la informacion proporcionada, por lo que no se puede documentar su comportamiento.
- Coste de despliegue: con 1,5 TB de repo y mas de 100B parametros activos, la inferencia self-hosted requiere infraestructura de cluster; el uso de la API gestionada es la alternativa practica para la mayoria de equipos.
- Sesgos y toxicidad: sin documentacion disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face (copia de terceros): https://huggingface.co/Sdayxwga/Kimi-K3.1pro
- Organizacion oficial en Hugging Face: https://huggingface.co/moonshotai
- Modelo oficial de referencia: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia oficial: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
- Blog tecnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Inicio de Kimi: https://www.kimi.ai
- Web de Moonshot AI: https://www.moonshot.ai
- Quickstart de API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- X (Twitter): https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
