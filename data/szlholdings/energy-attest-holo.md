# SZLHOLDINGS/energy-attest-holo

## Resumen

`SZLHOLDINGS/energy-attest-holo` no es un modelo de inteligencia artificial: es un Space estático de Hugging Face que sirve una página HTML autocontenida para mostrar el estado de "atestación energética" de la infraestructura de SZL Holdings. La página consulta en tiempo de visualización la API de salud de `a11oy` (para el estado de medidores NVML por motor) y la API pública de intensidad de carbono de National Grid ESO (para el mix de generación y la intensidad de la red eléctrica británica). No contiene pesos, tokenizador ni pipeline de inferencia.

El repositorio se publicó con licencia Apache-2.0 y metadatos mínimos (sin idiomas declarados, sin pipeline). La propia model card incluye un aviso fechado el 2026-12-01 que indica que el Space referenciado devuelve 404 en la API de Hugging Face y clasifica el estado como "repo-archived / space-down", de modo que las afirmaciones de disponibilidad del README son históricas. Cualquier evaluación como modelo debe partir de esta base: no hay modelo que evaluar.

La relevancia de la ficha es, por tanto, documental: sirve para identificar el artefacto, evitar confundirlo con un modelo y dejar constancia de su estado real y de sus dependencias en tiempo de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; página HTML estática con canvas 2D en JavaScript vanilla) |
| Parametros totales | no disponible (sin pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el artefacto es `index.html` + `README.md`) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento. El artefacto es un Space de tipo `static` (`sdk: static`, `app_file: index.html`) que se sirve tal cual desde la raíz del repositorio. La página se describe como autocontenida, sin CDN en tiempo de ejecución, sin librerías externas ni fuentes web, y dibuja una "retícula holográfica" con un único canvas 2D en JavaScript vanilla.

El funcionamiento depende de dos fuentes externas consultadas desde el cliente: el endpoint `/govern/health` de `a11oy` (estado por motor, alcanzabilidad NVML por medidor y recuento `engines_live/total`) y la API de Carbon Intensity de National Grid ESO (`/intensity` y `/generation`). La model card establece una doctrina de honestidad con tres etiquetas: MEASURED (el navegador observó la respuesta HTTP real), REPORTED (reenvío del autoinforme de un sistema upstream) y UNAVAILABLE (fuente inaccesible o capacidad ausente, nunca fabricada). Según esa doctrina, la energía queda en nulo si no hay un medidor NVML real que reporte, y el indicador Λ se presenta como conjetura advisory con techo de confianza 0,97 y nunca en verde.

## Capacidades

- No genera texto, código ni razonamiento: no es un modelo de lenguaje.
- No soporta tool calling ni function calling en el sentido de un LLM; realiza peticiones HTTP desde el navegador a dos APIs concretas.
- No tiene soporte de agentes ni de razonamiento multi-paso.
- No tiene capacidades multilingües declaradas.
- Visualización de estado de medidores energéticos por motor (LIVE/DOWN) y de alcanzabilidad NVML por medidor.
- Visualización de intensidad de carbono y mix de generación de la red eléctrica británica.
- Renderizado de una retícula holográfica en canvas 2D sin dependencias externas.
- Etiquetado explícito de la procedencia de cada dato (MEASURED, REPORTED, UNAVAILABLE).

## Casos de uso

- Panel de estado de infraestructura: servir una página estática que consulte `/govern/health` de `a11oy` y muestre por motor si está LIVE o DOWN, útil como vista de solo lectura sin backend propio.
- Auditoría de procedencia de datos: usar el etiquetado MEASURED/REPORTED/UNAVAILABLE para distinguir qué ha observado el navegador de lo que es autoinforme upstream en un panel operativo.
- Contexto de carbono para informes: consultar la intensidad y el mix de generación de National Grid ESO en el momento de la visualización para acompañar métricas de consumo con el contexto de red.
- Referencia de diseño para Spaces estáticos: reutilizar el patrón de `index.html` único, sin CDN ni fuentes externas, para publicar vistas ligeras en Hugging Face Spaces.
- Ejemplo de política de "no fabricar métricas": tomar la doctrina de energía nula sin medidor NVML como plantilla para paneles que deban evitar valores inventados.
- Documentación de estado de un repositorio: el banner fechado de la model card sirve como ejemplo de cómo registrar la caída de un Space (404 en la API) sin borrar el contenido histórico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU ni VRAM: es una página HTML estática servida por la infraestructura de Hugging Face Spaces.
- No hay pesos que cargar ni cuantizaciones que elegir.
- El coste de ejecución es el de un navegador cliente que renderiza un canvas 2D y realiza dos peticiones HTTP.
- No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles; dependen de la respuesta de `a11oy` y de la API de Carbon Intensity.
- Dependencia crítica: el propio Space referenciado devolvía 404 en la API de Hugging Face en la remedición del 2026-12-01, por lo que el despliegue no está operativo según la model card.

## Comparativa con modelos similares

No disponible. No existe una categoría de "modelos similares" porque el artefacto no es un modelo; los elementos comparables serían otros Spaces estáticos de paneles de estado, y no se dispone de datos de alternativas en la información proporcionada.

| Aspecto | energy-attest-holo | Modelo de lenguaje típico |
|---|---|---|
| Naturaleza | Página HTML estática | Red neuronal con pesos |
| Pesos | Ninguno | Safetensors/GGUF |
| Inferencia | No aplica | Requiere GPU/CPU |
| Licencia | Apache-2.0 | Variable |
| Estado | Space caído (404) según model card | No aplica |

## Limitaciones y advertencias

- No es un modelo de IA: no debe registrarse ni evaluarse como tal en catálogos de modelos.
- El Space referenciado devolvía 404 en la API de Hugging Face en la remedición del 2026-12-01; la model card clasifica el estado como "repo-archived / space-down" y declara históricas las afirmaciones de disponibilidad.
- La disponibilidad de medidores es una dependencia de ejecución separada y se relaya como REPORTED desde `a11oy`; sin evidencia NVML fresca, la energía queda UNAVAILABLE en rojo.
- El indicador Λ se declara conjetura advisory, nunca probada, con techo de confianza 0,97 y nunca en verde; no debe tratarse como métrica validada.
- Los datos de intensidad de carbono y mix de generación son contexto de red REPORTED, no consumo propio del sistema.
- Sin idiomas declarados ni pipeline en los metadatos de Hugging Face.
- La licencia Apache-2.0 permite uso comercial del código de la página, pero no hay garantía de funcionamiento de las APIs externas de las que depende.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/energy-attest-holo
- Space referenciado (caído según la model card): https://huggingface.co/spaces/SZLHOLDINGS/energy-attest-holo
- Perfil del autor: https://huggingface.co/SZLHOLDINGS
- API de salud de a11oy: https://szlholdings-a11oy.hf.space/api/a11oy/v1/govern/health
- National Grid ESO Carbon Intensity API: https://carbonintensity.org.uk
- Sitio del estate: https://a-11-oy.com
- Repositorio szl-energy-attest: https://github.com/szl-holdings/szl-energy-attest
- Licencia: https://huggingface.co/SZLHOLDINGS/energy-attest-holo/blob/main/LICENSE
