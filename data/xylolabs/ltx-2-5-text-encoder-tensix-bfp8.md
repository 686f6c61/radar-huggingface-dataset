# Xylolabs/LTX-2.5-Text-Encoder-Tensix-BFP8

## Resumen

Xylolabs/LTX-2.5-Text-Encoder-Tensix-BFP8 es un componente cuantizado del codificador de texto (text encoder) del modelo de generación de vídeo LTX-2.5 de Lightricks, publicado por Xylolabs. No es un modelo generativo completo, sino una pieza reutilizable del pipeline de image-to-video: el módulo que convierte las instrucciones de texto en representaciones latentes consumidas por el resto del sistema. Su interés radica en que está empaquetado específicamente para el hardware Tensix de Tenstorrent mediante la librería ttnn y el formato de coma flotante por bloques bfloat8_b (BFP8), lo que permite ejecutar la parte de codificación de texto en aceleradores Tenstorrent en lugar de GPU convencionales.

El repositorio ocupa 26,9 GB y se distribuye en formato PyTorch con pesos cuantizados, con acceso restringido (gated) que exige aceptar las condiciones en Hugging Face. La licencia aplicable es la LTX-2.x Community License Agreement, heredada del modelo base Lightricks/LTX-2.5. No se publican datos sobre número de parámetros, longitud de contexto, idiomas soportados ni benchmarks, por lo que la ficha se limita a lo verificable en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (componente text encoder del pipeline LTX-2.5) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block floating point: bfloat8_b (BFP8) y bfloat4_b (BFP4), con block0 |
| Idiomas soportados | no disponible |
| Licencia | ltx-2.x-community-license-agreement (other) |
| Formato de pesos | PyTorch (repositorio de 26,9 GB); empaquetado para ttnn/Tensix |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del codificador de texto (tipo de transformer, número de capas, dimensión de embeddings ni vocabulario). Lo que sí se explicita es el esquema de cuantización: block floating point con formatos bfloat8_b y bfloat4_b, orientado a la ejecución en núcleos Tensix de Tenstorrent a través de la librería ttnn. Este esquema agrupa valores en bloques que comparten un exponente y cuantiza las mantisas, reduciendo el ancho de banda de memoria y aprovechando las unidades de cómputo de bajo bit del acelerador.

No se han publicado detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de alineación (RLHF/DPO). Tampoco se documentan innovaciones técnicas adicionales más allá de la propia cuantización BFP y su integración con el stack ttnn.

## Capacidades

- Codificación de instrucciones de texto para el pipeline de generación de vídeo de LTX-2.5 (tarea declarada: image-to-video).
- Producción de representaciones latentes de texto consumibles por el resto del pipeline de difusión.
- Ejecución en hardware Tenstorrent Tensix mediante ttnn, con pesos en bfloat8_b y bfloat4_b.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo thinking.
- Soporte multilingüe: no disponible.

## Casos de uso

- Inferencia de image-to-video en aceleradores Tenstorrent: el componente sustituye al codificador de texto original dentro del pipeline LTX-2.5 para ejecutar la fase de condicionamiento textual en núcleos Tensix, evitando depender de GPU para esa etapa.
- Despliegue en clústeres con hardware Tenstorrent: equipos que ya operan tarjetas Tensix pueden integrar este codificador para servir cargas de generación de vídeo sin trasladar el pipeline a CUDA.
- Evaluación de cuantización BFP8/BFP4 en producción: permite medir la degradación de calidad del condicionamiento textual al pasar de precisión completa a coma flotante por bloques en un pipeline real de vídeo.
- Prototipado de pipelines híbridos CPU/Tensix: al ser un componente aislado, facilita aislar y depurar la etapa de codificación de texto en arquitecturas heterogéneas.
- Investigación sobre cuantización de text encoders en modelos de difusión de vídeo: sirve como referencia reproducible para estudiar el impacto de bfloat8_b y bfloat4_b en la fidelidad de la condición textual.
- Integración en servicios internos con acceso controlado: al estar el repositorio restringido (gated), encaja en entornos corporativos que requieren aceptar la licencia comunitaria antes de descargar los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 26,9 GB en disco, pero no se detalla el reparto entre pesos, buffers y precisión de ejecución.
- GPU recomendadas: no aplica como requisito principal; el componente está empaquetado para Tensix (Tenstorrent) vía ttnn. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: ttnn sobre hardware Tenstorrent; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LTX-2.5-Text-Encoder-Tensix-BFP8 | Text encoder cuantizado (BFP8/BFP4) para LTX-2.5 | no disponible | no disponible | LTX-2.x Community License | Gated en Hugging Face |
| Lightricks/LTX-2.5 (modelo base) | Pipeline image-to-video completo | no disponible | no disponible | LTX-2.x Community License | Público en Hugging Face |
| Codificador de texto original de LTX-2.5 | Text encoder en precisión completa | no disponible | no disponible | LTX-2.x Community License | Incluido en el modelo base |

No se dispone de datos de rendimiento ni de parámetros para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un componente, no un modelo autónomo: no genera vídeo ni texto por sí solo; requiere el resto del pipeline LTX-2.5.
- Acceso restringido (gated): es obligatorio aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia comunitaria LTX-2.x: impone restricciones de uso comercial que deben revisarse antes de desplegar en producción.
- La cuantización BFP8/BFP4 puede degradar la fidelidad del condicionamiento textual frente a precisión completa; no se publican métricas de esa degradación.
- Dependencia de hardware Tenstorrent: el empaquetado ttnn/Tensix limita su uso fuera de ese ecosistema.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos del codificador.
- Sin benchmarks publicados, no es posible validar su calidad frente al codificador original.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LTX-2.5-Text-Encoder-Tensix-BFP8
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Licencia: ltx-2.x-community-license-agreement (referenciada en la model card del repositorio)
