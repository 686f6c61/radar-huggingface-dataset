# SZLHOLDINGS/szl-khipu-kernels

## Resumen

SZLHOLDINGS/szl-khipu-kernels no es un modelo de lenguaje entrenado, sino un repositorio de tipo "model" que aloja una tarjeta (model card), licencia, avisos y recibos de auditoría. La propia model card, auditada el 2026-12-21 en el marco de una auditoría de los 401 repositorios de la organización SZLHOLDINGS, declara explícitamente que no contiene pesos de modelo ni código fuente de kernels: el listado son 12 archivos y 647.200 bytes, y nada del repositorio puede cargarse como modelo ni ejecutarse como código.

El propósito declarado es servir de documentación para unos kernels de referencia en NumPy que implementarían decisiones Λ (lambda) de carácter advisory y una atención denominada YARQA. Esos kernels no residen en este repositorio; el publicador actualiza únicamente la tarjeta y no publica ni atestigua el conjunto de archivos del paquete.

Su relevancia para desarrolladores e investigadores es, por tanto, la de un caso de estudio sobre trazabilidad y auditoría de artefactos en Hugging Face: un repositorio con pipeline `text-generation` y librería `kernels` que no entrega ningún artefacto ejecutable, con una calificación de primera clase ("first-class kernel release qualification") marcada como UNKNOWN. Para evaluar un modelo real de generación de texto no resulta utilizable; para entender cómo se documenta una publicación incompleta o pendiente de cualificación, sí.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo: kernels de referencia en NumPy (sin código en este repositorio) |
| Parámetros totales | No disponible (no hay pesos) |
| Parámetros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (Copyright 2026 SZL Holdings) |
| Formato de pesos | No disponible; no hay pesos. Contenido: model card, LICENSE, avisos, assets y recibos |

Datos adicionales del repositorio: ID `SZLHOLDINGS/szl-khipu-kernels`, autor `SZLHOLDINGS`, librería `kernels`, pipeline declarado `text-generation`, 0 descargas, 0 likes, tamaño del repo 0,0 GB, creado el 2026-11-26 y actualizado el 2026-12-24. Etiquetas: `kernels`, `governed-ai`, `khipu`, `lambda-gate`, `yarqa`, `numpy`, `szl-kind:card-only`, `szl-audit:2026-12-21`, `license:apache-2.0`, `region:us`.

## Arquitectura y entrenamiento

No existe una arquitectura de red neuronal ni un proceso de entrenamiento documentado en la información disponible. Lo que describe la tarjeta es un paquete de referencia en NumPy cuya versión revisada el 2026-09-30, en la revisión `de8cb70313269b135cf6ea2a9a842d3a39426dd0`, incluía las funciones `evaluate_lambda` y `yarqa_attn`. La tarjeta indica que otras importaciones mencionadas en un quickstart anterior (anatomy, greenlight, chaski, ayni, shard, bay, prefix y route) estaban ausentes de ese paquete revisado y no son ejemplos válidos para esta distribución.

El mecanismo Λ se describe como advisory, con `proven_trust=false` y la Conjetura 1 en estado OPEN. La tarjeta afirma que no hay mediciones de CUDA ni de energía disponibles y que no se formula ninguna reclamación de aceleración, superioridad frente a competidores ni de aplicación en producción. La base de código inspeccionada en GitHub es `szl-holdings/szl-khipu@e53e3d24b22e356eb986c373aee27b3b3e7947ec`; el publicador lee `hf/szl-khipu-kernels/README.md` y sube solo esa tarjeta al repositorio de tipo modelo. La tarjeta advierte de que la coincidencia de texto y la versión compartida 0.1.0 no establecen paridad de API con la fuente canónica más reciente ni con el repositorio de modelo `szl-khipu`.

## Capacidades

- No hay capacidades de generación de texto verificadas: el repositorio no contiene pesos ni código ejecutable.
- Ejemplo de API documentado (guardado): llamada a `kernels.get_kernel("SZLHOLDINGS/szl-khipu-kernels", revision=..., trust_remote_code=True)` con una revisión de 40 caracteres hexadecimales en minúscula; la tarjeta aclara que es un ejemplo de API, no una prueba de carga ni de ejecución satisfactoria.
- Kernels de referencia en NumPy descritos en la tarjeta: `evaluate_lambda` (decisión Λ advisory) y `yarqa_attn` (atención YARQA), presentes en la revisión revisada del paquete, no en este repositorio.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso y capacidades multilingües: no disponibles.
- Cualificación de release de kernel de primera clase: UNKNOWN. No se estableció ninguna revisión cualificada ni cliente `kernels` cualificado.
- La tarjeta no afirma instalación, importación, corrección de inferencia, paridad del árbol completo, salud del runtime CPU, revisión servida ni disponibilidad de endpoint.

## Casos de uso

- Auditoría de repositorios en Hugging Face: usar este repositorio como ejemplo real de artefacto etiquetado como modelo (`text-generation`, librería `kernels`) cuyo contenido es únicamente tarjeta y recibos, para calibrar heurísticas de detección automática de repositorios sin pesos.
- Revisión de seguridad en cadenas de suministro de modelos: la tarjeta documenta el riesgo de `trust_remote_code=True` y propone un guard de formato de revisión de 40 caracteres hexadecimales; se puede reutilizar como patrón de validación en scripts de carga internos.
- Referencia para políticas de trazabilidad: el esquema de recibos y auditorías (por ejemplo, el path `mesh/2026-12-21/org-model-audit/` en `SZLHOLDINGS/wave-logs`) sirve para diseñar registros de procedencia de artefactos en organizaciones con muchos repositorios.
- Inspección de implementaciones numéricas de referencia: si se obtiene un checkout local revisado del paquete en `github.com/szl-holdings/szl-khipu`, sus funciones NumPy (`evaluate_lambda`, `yarqa_attn`) son inspeccionables sin necesidad de un loader de proveedor, lo que encaja en flujos de revisión de código académico.
- Evaluación de reclamaciones de rendimiento: la tarjeta documenta explícitamente la ausencia de mediciones de CUDA y de energía; se puede emplear como caso de ejemplo de cómo separar reclamaciones verificadas de afirmaciones no medidas en informes técnicos.
- Pruebas de pipelines de descarga y almacenamiento en caché: un repositorio de 0,0 GB con 12 archivos permite validar comportamientos de herramientas de descarga cuando el tamaño declarado y el número de archivos son pequeños y no hay pesos.
- Docencia sobre licencias y atribución: el repositorio incluye un LICENSE Apache-2.0 y artefactos gráficos bajo CC BY 4.0, lo que ilustra la separación de licencias entre software y assets dentro de una misma tarjeta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica que no hay mediciones de aceleración, de CUDA/Triton ni de energía, y que no se formula ninguna reclamación de rendimiento.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el repositorio no contiene pesos ni un modelo ejecutable.
- GPU recomendadas: no disponible. La tarjeta señala que CUDA/Triton son UNAVAILABLE en la evidencia revisada.
- Encaje en GPU de consumo: no aplica al no existir checkpoint.
- Despliegue: no hay instructivo operativo; el único ejemplo de API es una llamada guarded a `kernels.get_kernel` con `trust_remote_code=True` y revisión hexadecimal de 40 caracteres, que la tarjeta califica como ejemplo no probado.
- Latencia y throughput: no disponibles. La tarjeta rechaza explícitamente reclamaciones de speedup.

## Comparativa con modelos similares

| Aspecto | SZLHOLDINGS/szl-khipu-kernels | Modelo de texto real en Hugging Face (cualquiera con safetensors/GGUF) | Repositorio de kernels cualificado en `kernels` |
|---|---|---|---|
| Contenido | Tarjeta, licencia, avisos y recibos (12 archivos, 647.200 bytes) | Pesos y configuración | Paquete de kernels con revisión verificable |
| Carga como modelo | No posible | Sí | No aplica (no es modelo) |
| Licencia | Apache-2.0 | Variable | Variable |
| Cualificación de release | UNKNOWN | No aplica | Verificada en el caso cualificado |
| Pipeline declarado | `text-generation` | `text-generation` | No aplica |

No se dispone de modelos comparables concretos dentro de la información proporcionada; no se listan alternativas por nombre, parámetros ni contexto porque no están disponibles en los datos recibidos.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni código de kernel; la propia tarjeta afirma que nada en él puede cargarse como modelo ni ejecutarse como código.
- Nombre y metadatos engañosos respecto al contenido: `library_name: kernels` y pipeline `text-generation` sin pesos ni kernels efectivos. Riesgo de que herramientas automáticas lo incorporen a catálogos como modelo listo para usar.
- Cualificación de release de kernel de primera clase: UNKNOWN. No hay cliente `kernels` cualificado ni revisión inmutable aprobada.
- Λ es advisory con `proven_trust=false` y Conjetura 1 OPEN; no debe interpretarse como mecanismo de control o cumplimiento en producción.
- Sin mediciones de CUDA ni de energía; no hay base para afirmar aceleración o eficiencia energética.
- `trust_remote_code=True` ejecuta Python del repositorio seleccionado; la tarjeta recomienda revisar el código y su procedencia antes de habilitarlo, y advierte de que fijar la revisión no establece seguridad.
- Paridad de API no demostrada entre la fuente canónica, el repositorio de modelo `szl-khipu` y este paquete; las importaciones del quickstart antiguo no están presentes en la distribución revisada.
- Sin idiomas soportados ni contexto definidos; no hay datos de sesgo ni de alucinación porque no hay modelo de lenguaje.
- Licencia Apache-2.0 permite uso comercial del contenido presente, pero la tarjeta restringe explícitamente la autoridad de producción y control; los assets gráficos van bajo CC BY 4.0.
- Evidencia histórica: las revisiones citadas (por ejemplo `de8cb70313269b135cf6ea2a9a842d3a39426dd0` y `e53e3d24b22e356eb986c373aee27b3b3e7947ec`) son observaciones, no aprobaciones de publicación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-khipu-kernels
- Organización: https://huggingface.co/SZLHOLDINGS
- Space Command Lab: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Fuente canónica en GitHub: https://github.com/szl-holdings/szl-khipu
- README revisado de la tarjeta: https://github.com/szl-holdings/szl-khipu/blob/8d06c9333b636a86a27d88feb49097906833af30/hf/szl-khipu-kernels/README.md
- Baseline GitHub inspeccionado: https://github.com/szl-holdings/szl-khipu/tree/e53e3d24b22e356eb986c373aee27b3b3e7947ec
- Revisión del repositorio de modelo (2026-09-30): https://huggingface.co/SZLHOLDINGS/szl-khipu-kernels/tree/de8cb70313269b135cf6ea2a9a842d3a39426dd0
- Auditoría de organización (referenciada en la tarjeta): repositorio `SZLHOLDINGS/wave-logs`, path `mesh/2026-12-21/org-model-audit/`
- Arte gráfico (CC BY 4.0): https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/kit/logos/orbit-v2/suite/szl-icon-32.svg
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
