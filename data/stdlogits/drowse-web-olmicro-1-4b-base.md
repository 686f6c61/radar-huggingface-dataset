# stdlogits/drowse-web-olmicro-1.4b-base

## Resumen

`stdlogits/drowse-web-olmicro-1.4b-base` es la variante empaquetada para navegador del modelo base `allenai/olmicro-1.4b-base`, publicada por el desarrollador stdlogits para alimentar drowse.ai, una herramienta de interpretabilidad que ejecuta el modelo en el dispositivo mediante WebGPU y permite leer y dirigir su generacion mientras se produce. El problema que resuelve es el de disponer de un modelo de completado de texto pequeno (1,4 mil millones de parametros) ejecutable integramente en GPU del navegador, con pesos cuantizados a 4 bits y artefactos auxiliares para interpretar y manipular la representacion interna.

El repositorio contiene los pesos cuantizados, el tokenizador y un paquete de geometria base (estadisticas neutras y la configuracion por defecto de variedades conceptuales para cada contexto). Las lentes R y S del modelo se publican por separado en el repositorio de instrumentos. El motor de inferencia es melatonin, el motor WebGPU de drowse.

Es relevante ahora por su enfoque: no es un modelo afinado para instrucciones, sino un modelo base de completado bruto orientado a investigacion de interpretabilidad en cliente, con licencias por componente y verificacion de integridad SHA-256 de cada archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en detalle; la model card menciona proyecciones DeltaNet (`a_proj`, `b_proj`) en float16, lo que indica componentes de atencion lineal/DeltaNet |
| Parametros totales | 1,4 mil millones (segun el identificador del modelo) |
| Parametros activos | no aplicable (no se indica que sea MoE) |
| Longitud de contexto | 2048 y 4096 tokens |
| Tipos de cuantizacion | `q4f32_1`: pesos de 4 bits con computo en float32; GPTQ en grupos de 32 con escala float16; `a_proj` y `b_proj` de DeltaNet en float16 |
| Idiomas soportados | no disponible |
| Licencia | `other` / `mixed-artifact-licenses` (detalle por componente en `LICENSES.md`) |
| Formato de pesos | artefactos propios de navegador derivados de la revision fuente `fa0993b...` de `allenai/olmicro-1.4b-base`; tamano del repo 0,8 GB |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada de `allenai/olmicro-1.4b-base`, un modelo base de completado de texto. La model card no detalla la arquitectura completa ni los datos de entrenamiento; si menciona de forma explicita proyecciones `a_proj` y `b_proj` asociadas a DeltaNet (familias de atencion lineal con estado recurrente), lo que sugiere una arquitectura hibrida o con mecanismos de atencion lineal, aunque no se ofrece confirmacion completa ni composicion del dataset, numero de tokens, ni si hubo fases de RLHF o DPO.

En la parte de procesamiento, el repo describe el proceso de conversion reproducible: `browser-runtime/convert_q4_artifacts.py` en `stdlogits/drowse.ai` cuantiza la fuente a 4 bits con GPTQ en grupos de 32, con una escala float16 por grupo, manteniendo `a_proj` y `b_proj` de DeltaNet en float16. El paquete de geometria base se ajusta con melatonin mediante `webui/scripts/build-hosted-whitener.mjs`, y `hosted-pack-artifacts.json` lista los archivos con sus digests.

## Capacidades

- Generacion de texto por completado bruto (modelo base, sin ajuste de instrucciones).
- Contexto de 2048 y 4096 tokens, seleccionable segun la configuracion.
- Instalacion y ejecucion en el navegador via WebGPU con el motor melatonin.
- Lectura y direccion ("steering") de la generacion mediante lentes R y S publicadas en el repositorio de instrumentos.
- Paquete de geometria base: estadisticas neutras y variedades conceptuales por defecto para cada contexto, utiles para interpretabilidad.
- No se documentan capacidades de codigo especializadas, matematicas avanzadas, vision, audio, tool calling ni agentes multi-paso.
- Idiomas: no disponible.

## Casos de uso

- Investigacion de interpretabilidad en el navegador: cargar los pesos cuantizados y las lentes R/S para inspeccionar activaciones y variedades conceptuales mientras el modelo completa texto, sin depender de servidores externos.
- Prototipado de herramientas de direccion de comportamiento ("steering"): aplicar las variedades conceptuales incluidas para modular la generacion y observar el efecto en la salida.
- Educacion y demostraciones de mecanica interna de modelos: usar el paquete de geometria base y las estadisticas neutras para ilustrar conceptos de representacion en tiempo real.
- Aplicaciones offline en el cliente: completado de texto en entornos sin conectividad, aprovechando los 2048/4096 tokens de contexto y el peso de 0,8 GB del repositorio.
- Pruebas de cuantizacion y reproducibilidad: verificar la conversion GPTQ documentada (grupos de 32, escala float16) y comprobar la integridad SHA-256 de los artefactos descargados por el catalogo de drowse.ai.
- Experimentos de investigacion con modelos base pequenos: comparar comportamiento de completado con el modelo base original `allenai/olmicro-1.4b-base` frente a la variante cuantizada y empaquetada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos de 4 bits (grupos de 32, escalas float16) sobre 1,4 mil millones de parametros, el repositorio completo ocupa 0,8 GB; el espacio en memoria es del orden de 1 GB o menos, mas el contexto y las estructuras de estado.
- GPU recomendadas: no disponibles datos especificos; el requisito practico es un navegador con soporte de WebGPU.
- Cabe en GPU de consumo con WebGPU (cualquier GPU moderna compatible); no se especifican modelos concretos.
- Opciones de despliegue: motor melatonin (WebGPU) dentro de drowse.ai; instalacion mediante el catalogo de la aplicacion con verificacion SHA-256.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `stdlogits/drowse-web-olmicro-1.4b-base` | 1,4 B | 2048 y 4096 tokens | 4 bits GPTQ (`q4f32_1`) | `mixed-artifact-licenses` | Hugging Face, instalacion via drowse.ai |
| `allenai/olmicro-1.4b-base` | 1,4 B | no disponible | pesos fuente | no disponible | Hugging Face |
| `stdlogits/drowse-web-olmicro-1.4b-base-instruments` | no aplicable (lentes R y S) | no aplicable | no aplicable | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un modelo base de completado bruto: no esta ajustado para instrucciones ni para dialogos, por lo que puede responder de forma poco alineada a peticiones conversacionales.
- Riesgo de alucinacion inherente a un modelo de 1,4 B sin ajuste especifico de seguridad documentado.
- Idiomas soportados no disponibles; el comportamiento multilingue no esta garantizado.
- Licencia por componente (`mixed-artifact-licenses`): es obligatorio revisar `LICENSES.md` antes de cualquier uso comercial, ya que las condiciones pueden variar entre pesos, tokenizador y paquete de geometria.
- Los artefactos estan pensados para ejecutarse a traves de drowse.ai y su motor melatonin; su uso fuera de ese entorno no esta documentado.
- La cuantizacion a 4 bits introduce perdida de precision frente al modelo base original.
- El repositorio no incluye las lentes R y S; sin el repositorio de instrumentos no se pueden realizar lecturas interpretables completas.
- No se documentan capacidad de tool calling, agentes ni tareas de codigo o matematicas especializadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/drowse-web-olmicro-1.4b-base
- Modelo base: https://huggingface.co/allenai/olmicro-1.4b-base
- Revision fuente citada: https://huggingface.co/allenai/olmicro-1.4b-base/tree/fa0993b51e6b1d0152332f4988edb7ddf9c66aeb
- Repositorio de instrumentos (lentes R y S): https://huggingface.co/stdlogits/drowse-web-olmicro-1.4b-base-instruments
- Licencias: https://huggingface.co/stdlogits/drowse-web-olmicro-1.4b-base/blob/main/LICENSES.md
- Aplicacion: https://drowse.ai
- Motor WebGPU melatonin: https://github.com/stdlogits/melatonin
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
