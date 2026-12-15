# weavetab/gate-1

## Resumen

Weavetab Gate v1.1 (identificador `weavetab/gate-1`) es un conjunto de pesos ONNX cuantizados para el motor de decisión multimodal zero-shot local-first Weavetab Gate, escrito en Rust y con bindings nativos para Node.js y Python. El repositorio ocupa aproximadamente 0,2 GB y contiene los pesos del codificador de texto zero-shot NLI (72,2 MB en cuantización) junto con un codificador visual basado en TinyCLIP.

El modelo resuelve tareas de clasificación zero-shot sobre texto e imagen sin necesidad de entrenamiento adicional, ejecutándose de forma local en el dispositivo. Es relevante porque combina un pipeline de inferencia en Rust con pesos ONNX cuantizados (int8/int4) de pequeño tamaño, lo que permite desplegarlo en entornos con recursos limitados y sin dependencia de servicios en la nube.

La arquitectura subyacente deriva de `MoritzLaurer/deberta-v3-xsmall-zeroshot-v1.1-all-33` para el codificador de texto y de `wkcn/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M` para el codificador visual, ambos bajo licencia MIT, con el empaquetado final publicado bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador NLI zero-shot basado en DeBERTa-v3-xsmall (texto) + TinyCLIP ViT-8M/16 con encoder de texto 3M (vision) |
| Parametros totales | no disponible (pesos ONNX cuantizados de 72,2 MB para texto; repo total 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8, int4 |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (con atribuciones MIT de los modelos base en NOTICE) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo combina dos codificadores: por un lado, un codificador de texto para inferencia de lenguaje natural (NLI) orientado a clasificación zero-shot, derivado de `MoritzLaurer/deberta-v3-xsmall-zeroshot-v1.1-all-33`; por otro, un codificador visual derivado de `wkcn/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M`, que aporta la componente multimodal. Los pesos se distribuyen en formato ONNX cuantizado en int8 e int4, con el objetivo de reducir el tamaño y facilitar la ejecución local.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en los modelos base. La innovación principal del paquete no está en el entrenamiento, sino en el empaquetado: pesos cuantizados de pequeño tamaño (72,2 MB de texto) integrados en un runtime en Rust con bindings para Node.js y Python, pensado para inferencia local-first.

## Capacidades

- Clasificación zero-shot de texto mediante NLI.
- Clasificación zero-shot multimodal (texto e imagen) gracias al codificador TinyCLIP.
- Ejecución local en dispositivo con runtime en Rust.
- Bindings nativos para Node.js (`@weavetab/gate`), Python (`weavetab-gate`) y crates.io (`weavetab-gate`).
- Inferencia con pesos cuantizados int8 e int4 en formato ONNX.
- Soporte de idioma inglés (único idioma declarado).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Moderación de contenido local: el modelo puede clasificar texto e imágenes contra etiquetas definidas en tiempo de inferencia (zero-shot), sin reentrenamiento, ejecutándose en el propio dispositivo gracias a los pesos ONNX cuantizados.
- Enrutamiento de tickets de soporte: clasificación zero-shot de mensajes entrantes en categorías configurables (facturación, incidencias técnicas, etc.) dentro de un backend Node.js mediante `@weavetab/gate`.
- Filtrado de imágenes en pipelines de ingesta: uso del codificador TinyCLIP para etiquetar o descartar imágenes según categorías definidas dinámicamente, con inferencia local y sin llamadas a API externas.
- Clasificación de documentos en aplicaciones de escritorio: integración del runtime Rust en aplicaciones locales para categorizar texto sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Prototipado rápido de clasificadores: al ser zero-shot, permite validar esquemas de etiquetas antes de entrenar un modelo supervisado, usando Python (`pip install weavetab-gate`) en notebooks o scripts.
- Despliegue en entornos con recursos limitados: el tamaño reducido de los pesos (72,2 MB de texto, repo de 0,2 GB) y las cuantizaciones int8/int4 permiten ejecutar la inferencia en dispositivos edge o contenedores pequeños.
- Clasificación multimodal en servicios web: combinación de texto e imagen en una única llamada de decisión dentro de un servicio Node.js, útil para validar contenido subido por usuarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos de texto cuantizados ocupan 72,2 MB y el repositorio completo 0,2 GB, por lo que la huella de memoria es reducida y compatible con CPU.
- GPU recomendadas: no disponible; el diseño local-first en Rust sugiere ejecución en CPU, sin requisitos de GPU documentados.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño de los pesos, es plausible su ejecución en hardware modesto, pero no hay datos oficiales.
- Opciones de despliegue: runtime propio Weavetab Gate (Rust), con bindings para Node.js (`@weavetab/gate`), Python (`weavetab-gate`) y crates.io (`cargo add weavetab-gate`); pesos en formato ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| weavetab/gate-1 | Zero-shot NLI multimodal (ONNX cuantizado) | no disponible (72,2 MB texto cuantizado) | no disponible | Apache-2.0 | Hugging Face, npm, PyPI, crates.io |
| MoritzLaurer/deberta-v3-xsmall-zeroshot-v1.1-all-33 | Zero-shot NLI (texto) | no disponible | no disponible | MIT | Hugging Face |
| wkcn/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M | CLIP multimodal (vision-texto) | ViT-8M + texto 3M | no disponible | MIT | Hugging Face |

Los dos modelos base son los componentes directos de gate-1; gate-1 añade el empaquetado ONNX cuantizado y el runtime en Rust con bindings. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no hay soporte multilingüe declarado.
- Al ser un modelo zero-shot basado en NLI, la precisión depende de la formulación de las etiquetas y puede degradarse en dominios muy específicos.
- Riesgo de alucinación o clasificación errónea en entradas ambiguas o fuera de distribución; no se documentan métricas de calibración.
- No se dispone de información sobre sesgos; al derivar de modelos base entrenados con datos web, es esperable heredar sesgos de esos corpus.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las atribuciones MIT de los modelos base recogidas en el archivo NOTICE.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es mínima.
- No hay documentación sobre longitud de contexto, latencia ni requisitos de hardware oficiales, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/weavetab/gate-1
- GitHub: https://github.com/Weavetab/gate
- npm: `npm install @weavetab/gate`
- PyPI: `pip install weavetab-gate`
- crates.io: `cargo add weavetab-gate`
- Web: https://weavetab.dev
- Contacto: contact@weavetab.dev
- Modelo base texto: https://huggingface.co/MoritzLaurer/deberta-v3-xsmall-zeroshot-v1.1-all-33
- Modelo base vision: https://huggingface.co/wkcn/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M
- Modelo base ONNX: https://huggingface.co/cnmoro/gliclass-edge-v3.0-onnx
