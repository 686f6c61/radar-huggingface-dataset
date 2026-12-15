# Snapkitty/sovereign-context-tools

## Resumen

Snapkitty/sovereign-context-tools no es un modelo de lenguaje, sino un conjunto de herramientas de desarrollo publicadas en el Hub de Hugging Face bajo el identificador Snapkitty/sovereign-context-tools. El paquete agrupa tres componentes de software en JavaScript/Node.js (Edualc, Abzu y Bifrost) orientados a gestionar el contexto de sesiones con Claude mediante un linter determinista de cinco pasadas que actúa como puerta de compresión de contexto. El problema que aborda es la pérdida de coherencia y de información acumulada cuando una sesión de depuración con un agente de código se satura de ruido (trazas de pila, conversación iterativa, errores de prueba) y el desarrollador debe reiniciar la conversación.

La propuesta técnica es un "linter-gated context sovereign": cuando el linter confirma que un módulo es correcto, se dispara un recolector de basura de contexto (Abzu) que sella el estado en un registro WORM y emite un paquete de traspaso (Bifrost) para abrir una sesión nueva de Claude con menos de 10.000 tokens y solo la información verificada. Si el linter falla, no se purga nada. La ficha se redacta como corresponde a una entrada del Hub, pero conviene advertir de entrada que la información disponible no describe pesos, arquitectura de red neuronal ni parámetros: no hay ningún modelo entrenado implicado.

El repositorio se publicó el 3 de septiembre de 2026 y se actualizó el 7 de octubre de 2026, con 0 descargas y 0 likes en el momento de la consulta. La licencia declarada es "sovereign-source-license" (etiqueta `license: other`), distinta de la insignia MIT que aparece en el README, lo que constituye una discrepancia relevante para cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; conjunto de herramientas Node.js (Edualc, Abzu, Bifrost) |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible como ventana de modelo; el README menciona sesiones de Claude de menos de 10.000 tokens tras la compresión |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible |
| Licencia | sovereign-source-license (etiqueta `license: other` en el Hub; el README muestra una insignia MIT) |
| Formato de pesos | No disponible (no hay pesos; distribución vía npm: `@snapkitty/edaulc`, `@snapkitty/abzu`, `@snapkitty/bifrost`) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento. El sistema se compone de tres piezas de software coordinadas por eventos. Edualc es un linter determinista de cinco pasadas, sin dependencias y sin uso de IA, que vigila estructura (pasada 1, "Enochian", LTR), ausencia de stubs y código falso (pasada 2, "Latin", LTR), invariantes como que TypeScript nunca posea criptografía (pasada 3, "Hebrew", RTL), ausencia de secretos y violaciones de misión (pasada 4, "Arabic", RTL) e integridad estructural de raíz (pasada 5, "Aramaic", RTL). Las pasadas se etiquetan con nombres de escrituras antiguas y direcciones de lectura, pero son comprobaciones deterministas sobre ficheros.

Abzu es el recolector de basura de contexto: se suscribe a los eventos del linter y, solo cuando las cinco pasadas devuelven "METATRON: YES", ejecuta la purga, escribe un sello WORM y emite un paquete Bifrost. Bifrost es el orquestador de traspaso que lanza sesiones nuevas de Claude a partir de ese paquete. El despliegue descrito en el README arranca tres procesos: el linter escuchando en `ABZU_URL=http://127.0.0.1:7070`, el recolector Abzu y el orquestador Bifrost con una `ANTHROPIC_API_KEY`. No se documentan datos de entrenamiento, dataset, RLHF ni innovaciones de inferencia porque no existe inferencia de un modelo propio.

## Capacidades

- Verificación determinista de módulos de código mediante cinco pasadas de linter sin dependencias externas.
- Compresión condicionada de contexto: la purga solo se ejecuta tras la confirmación del linter, de modo que un fallo congela el estado y retiene toda la información.
- Registro WORM (write once, read many) del estado certificado como final.
- Emisión de paquetes de traspaso (Bifrost) para inicializar sesiones nuevas de Claude con contexto reducido.
- Orquestación de sesiones de Claude mediante la API de Anthropic, con la clave proporcionada por el usuario.
- Ejecución local en tres procesos independientes (linter, recolector y orquestador).
- No se documentan capacidades de generación de texto, razonamiento, visión, audio, tool calling propio ni multilingüismo más allá de las etiquetas de escrituras usadas en las pasadas del linter.

## Casos de uso

- Depuración de sesiones largas con agentes de código: cuando la conversación se satura de trazas de pila y errores de prueba, el linter certifica el módulo corregido y Abzu comprime el contexto, permitiendo continuar en una sesión nueva de Claude con menos de 10.000 tokens y sin perder la lógica verificada.
- Integración en pipelines de CI: Edualc puede ejecutarse como paso de verificación (`npx @snapkitty/edaulc ./src ./lib`) para bloquear código con stubs, secretos o violaciones de invariantes antes de fusionar.
- Control de fugas de secretos: la pasada 4 ("Arabic") está diseñada para detectar secretos y violaciones de misión, lo que la hace útil como puerta previa a commits o despliegues.
- Auditoría de invariantes arquitectónicos: la pasada 3 ("Hebrew") impone que TypeScript no posea criptografía, un caso concreto de regla de arquitectura que puede adaptarse a otros proyectos.
- Traspaso entre sesiones de desarrollo: Bifrost permite reconstruir el estado de trabajo en una sesión nueva de Claude sin pegar manualmente todo el historial ni resumirlo, evitando la pérdida de casos límite.
- Trazabilidad de decisiones: el sello WORM de Abzu deja constancia de qué estado se certificó como final y cuándo, lo que facilita revisiones posteriores.
- Automatización de flujos con Claude: el orquestador lanza sesiones nuevas con la API de Anthropic, de modo que puede encadenarse con scripts propios de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU ni VRAM: no hay inferencia de un modelo propio; el linter es determinista y sin dependencias.
- Requiere Node.js y npm para instalar `@snapkitty/edaulc`, `@snapkitty/abzu` y `@snapkitty/bifrost`.
- Requiere una `ANTHROPIC_API_KEY` para que Bifrost lance sesiones de Claude, con el coste de API asociado.
- Despliegue local en tres procesos: linter en `http://127.0.0.1:7070`, recolector Abzu y orquestador Bifrost.
- Latencia y throughput: no disponibles; el README describe el linter como instantáneo, sin cifras medidas.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de paquete.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos o herramientas comparables de la misma categoría (gestión de contexto para agentes de código con linter determinista).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse como tal ni esperarse pesos, arquitectura o benchmarks de inferencia.
- Discrepancia de licencia: el Hub declara `license: other` con nombre "sovereign-source-license", mientras que el README muestra una insignia MIT. Antes de cualquier uso comercial debe revisarse el fichero LICENSE enlazado.
- Dependencia de un proveedor externo: Bifrost necesita la API de Anthropic y una clave, con coste y sujeción a los términos de ese servicio.
- El README está redactado con un tono promocional y referencias simbólicas (nombres de escrituras antiguas, "METATRON", "digital masonry") que no aportan garantías técnicas; las afirmaciones sobre eficacia no están respaldadas por datos publicados.
- Sin descargas ni likes en el momento de la consulta, y sin evidencia de uso en producción ni de revisión por terceros.
- No se documentan idiomas soportados ni cobertura de pruebas del propio linter.
- Riesgo de que las reglas de las cinco pasadas sean específicas del proyecto del autor y no se adapten sin trabajo adicional a otros códigos base.
- El README menciona un origen en una suscripción de 20 dólares y una fecha de mayo de 2026, lo que refuerza el carácter personal del proyecto y la ausencia de un proceso de validación formal.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sovereign-context-tools
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/sovereign-context-tools
- Licencia: https://huggingface.co/Snapkitty/sovereign-context-tools/blob/main/LICENSE
- npm `@snapkitty/edaulc`: https://www.npmjs.com/package/@snapkitty/edaulc
- npm `@snapkitty/abzu`: https://www.npmjs.com/package/@snapkitty/abzu
- npm `@snapkitty/bifrost`: https://www.npmjs.com/package/@snapkitty/bifrost
- Ko-fi: https://ko-fi.com/snapkittycollective
- GitHub Sponsors: https://github.com/sponsors/SNAPKITTYWEST
