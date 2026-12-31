# nishiyanto/ComfyUI-ElizaNano

## Resumen

ComfyUI-ElizaNano es un paquete de nodos personalizados para ComfyUI orientado a la generacion de imagenes con el modelo Krea-2 en hardware antiguo (tarjetas Tesla T4, arquitectura Turing SM75). Desarrollado por el usuario nishiyanto, no es un modelo de pesos en si, sino un conjunto de nodos de inferencia: en la version v2.1.0 unifica los 10 nodos de la v1 con 7 nodos nuevos nativos de Krea-2.

El repositorio resuelve el problema de ejecutar un modelo de difusion de 16 canales latentes 5D sobre GPU sin soporte de atencion eficiente moderna, mediante tecnicas de presupuesto computacional (muestreo a media resolucion con salto a resolucion completa), branching temprano, inyeccion de referencia de key/value (RefMod) y un paso final de "pulido" a 2048x2048 con fallback por teselas si hay riesgo de OOM.

Es relevante porque documenta con honestidad que la verificacion es solo por tests unitarios en CPU (19/19 PASS) y comprobacion de sintaxis JS, sin ejecuciones reales en GPU registradas. El propio README advierte de que la paridad de calidad de RefMod frente a `ref_latents` nativo y las mediciones reales de VRAM y tiempos no estan comprobadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nodos de inferencia para modelo de difusion Krea-2 (latentes 16 canales, 5D `[B,16,T,H,W]`); el modelo base no se describe en detalle |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no aplica / no disponible (modelo de difusion de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de nodos; no se distribuyen pesos en la informacion disponible) |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye un modelo, sino que implementa nodos que orquestan la inferencia de Krea-2 en ComfyUI. Los nodos se apoyan en la API `comfy.sample.sample_custom(model, noise, cfg, sampler, sigmas, positive, negative, latent_image, noise_mask=None, callback=None, disable_pbar=False, seed=None)`, que el autor indica coincidir con la firma real de upstream ComfyUI master. Las pasadas parciales arrancan de latente limpio con ruido unitario (flujo CONST) y deshacen el reescalado `samples / (1 - sigma_last)` de ComfyUI.

Los latentes de Krea-2 son 5D de 16 canales `[B,16,T,H,W]`; los nodos River6, BranchGarden, Polish2K y los helpers de reescalado operan sobre `shape[-2:]` preservando `T`. El nodo de auditoria (`ElizaNanoModelAuditV2`) comprueba numero de bloques, `wk_rows == 1536`, dtypes y las capas `.wo` protegidas de `b01` y `b22–27`. No consta informacion sobre datos de entrenamiento, RLHF/DPO ni innovaciones del modelo base.

## Capacidades

- Generacion de imagenes con Krea-2 a distintas resoluciones (512x512, 1024x1024 y 2048x2048).
- Muestreo con presupuesto computacional ajustable (`ElizaNanoRiver6Sampler`): tronco a media resolucion, salto de upscale con `x0` limpio y finalizacion a resolucion completa, con CFG 1.0.
- Branching temprano a 512x512 con `delta_fork_noise`, poda de consenso/outliers por coseno y finalizacion secuencial a 1024x1024 (`ElizaNanoBranchGarden`).
- Inyeccion de referencia de atencion (RefMod): extraccion de K/V de tokens de imagen post-`qknorm` y pre-RoPE en los bloques `b04–b21`, con hasta 128 tokens y coordenadas RoPE por token (`ElizaNanoRefModExtract`).
- Aplicacion de K/V de referencia solo en el rango `sigma ∈ [0.3464, 0.5590]`, excluyendo `b23` por invariante (`ElizaNanoRefModApply`).
- Pulido a 2048x2048 con una pasada de MLP troceada y fallback de 4 teselas con particion de unidad tipo Hann (`ElizaNanoPolish2K`).
- Conversion determinista de profundidad + RGB a nube 3DGS en formatos `.ply` y `.splat`, sin dependencias de MoGe-2 ni SHARP (`ElizaNanoDepthTo2DGS`).
- Auditoria de integridad del modelo y de capas protegidas (`ElizaNanoModelAuditV2`).
- No se documentan capacidades de texto, codigo, matematicas, tool calling, agentes ni multilingue.

## Casos de uso

- Generacion de imagenes en tarjetas Tesla T4: el repositorio esta disenado especificamente para SM75, y los nodos de muestreo permiten ejecutar Krea-2 a 512x512 y 1024x1024 trabajando parte del proceso a media resolucion para reducir el coste.
- Superresolucion controlada a 2048x2048: `ElizaNanoPolish2K` aplica una pasada de pulido a resolucion final y, si la memoria es insuficiente, recurre a 4 teselas con feathering Hann, adecuado para pipelines de produccion con VRAM limitada.
- Reutilizacion de una imagen de referencia: los nodos RefMod extraen y aplican K/V de referencia en un rango acotado de sigma, util para mantener coherencia de identidad o estilo sin invocar `ref_latents` nativo.
- Conversion a activos 3D: `ElizaNanoDepthTo2DGS` convierte pares de profundidad y RGB en archivos 3DGS `.ply`/`.splat`, aprovechable en visores WebGL, Unity o Blender que acepten estos formatos.
- Auditar modelos ComfyUI antes de producción: `ElizaNanoModelAuditV2` verifica recuento de bloques, dimensiones `wk_rows` y capas protegidas, util como check de integridad en despliegues automatizados.
- Investigacion y benchmarking de muestreo: BranchGarden permite experimentar con branching temprano y poda por coseno como alternativa al muestreo secuencial completo.
- Ejecucion sin dependencias propietarias: el autor indica que la conversion 3DGS es comercialmente segura y no usa MoGe-2 ni SHARP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El README solo aporta verificaciones de ingenieria: 19/19 tests unitarios en CPU PASS, sintaxis JS limpia con `node --check` y coincidencia de firma con `sample_custom`. Se afirma explicitamente que no hay ejecuciones reales en GPU de v2.1.0 registradas, ni tiempos de reloj a 512x512 y 1024x1024, ni mediciones de VRAM a 2048x2048.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU objetivo: NVIDIA Tesla T4 (SM75). No se recomiendan ni descartan otras GPU.
- Compatibilidad con GPU de consumo: no disponible; el diseno apunta a T4 y no hay documentacion sobre RTX 4090, 3090 ni similares.
- Opciones de despliegue: ComfyUI mediante instalacion del paquete en `ComfyUI/custom_nodes/ComfyUI-ElizaNano`. No se indican vLLM, llama.cpp, Ollama ni TGI (no aplican al paquete).
- Latencia y throughput estimados: no disponibles. El README aclara que esos datos deben medirse aun con `ElizaNano_v2_Push_and_Run.ipynb` en una T4.
- El propio paquete incluye un mecanismo de mitigacion de OOM para 2048x2048 (4 teselas), lo que sugiere que la pasada completa puede exceder la memoria disponible en T4.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos sobre otros paquetes de nodos equivalentes de ComfyUI, ni parametros o benchmarks comparables de Krea-2.

## Limitaciones y advertencias

- No hay ejecucion real en GPU documentada para la version 2.1.0; el correcto funcionamiento en produccion esta por verificar.
- La paridad de calidad de RefMod frente al `ref_latents` nativo no esta comprobada: coincide la matematica (`qknorm -> rope -> repeat_interleave -> attention`), pero no se ha evaluado con pesos reales.
- El warm-start L2 no esta implementado (eliminado de las entradas de River-6).
- Un `EmptyLatentImage` crudo (4 canales, 4D) no es compatible; hay que construir el latente con `comfy.sample.fix_empty_latent_channels` para obtener los 16 canales 5D.
- Solo el 1% de los datos de seguridad en la ficha no aplicaria: no hay licencia declarada, por lo que el uso comercial no esta explicitamente autorizado salvo por la afirmacion de que la conversion 3DGS es "commercial-safe".
- No consta documentacion sobre sesgos, riesgo de alucinacion ni idiomas; al ser una herramienta de generacion de imagen, el riesgo esta en la calidad y fidelidad visual, no verificada aun en calidad.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere madurez de ecosistema muy temprana.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nishiyanto/ComfyUI-ElizaNano
- Notebook de verificacion en T4 citado en el README: `ElizaNano_v2_Push_and_Run.ipynb` (ruta relativa al repositorio, no se proporciona URL directa)
- No se ha encontrado ningun paper, blog, demo ni otro enlace en la informacion proporcionada.
