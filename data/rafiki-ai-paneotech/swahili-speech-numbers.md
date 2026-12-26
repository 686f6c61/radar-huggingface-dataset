# rafiki-ai-paneotech/swahili-speech-numbers

## Resumen

Kiswahili number normaliser for speech es un paquete de reglas escrito en TypeScript, sin dependencias, desarrollado por Rafiki AI (PANEOTECH PTY LTD) y publicado como release de investigación. No es un modelo de lenguaje: es una librería de normalización de texto orientada a motores de voz (TTS y pipelines de lectura de cantidades) para kiswahili, con soporte secundario de francés e inglés.

Resuelve un problema concreto de los sistemas de síntesis de voz: los motores TTS leen mal cadenas numéricas como "KSh 2,350" o "saa 8:00" en kiswahili. La librería expone `speakNumbers`/`normaliseForSpeech`, que convierte cifras y símbolos en palabras siguiendo la convención kiswahili (hora contada desde el amanecer, concordancia de clase nominal en numerales, nombres de moneda), y `readQuantities`, que hace el camino inverso y extrae cantidades escritas en palabras, incluyendo una lista cerrada de términos de jerga Sheng para dinero.

Su relevancia es de nicho pero práctica: cubre una laguna en las herramientas de habla para lenguas de África oriental, con licencia MIT y ejecución pura en Node 22.6 o superior sin entorno ni red. El alcance es reducido (reglas deterministas, no aprendizaje automático) y el propio autor advierte de que la revisión lingüística por hablantes nativos está pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: paquete de reglas deterministas en TypeScript, sin dependencias |
| Parametros totales | No aplica (no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (procesamiento por cadena de texto, sin ventana) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Kiswahili (sw), frances (fr), ingles (en); borrador de kirundi (rn) desactivado por defecto |
| Licencia | MIT (PANEOTECH PTY LTD) |
| Formato de pesos | No aplica: codigo fuente TypeScript (`src/index.ts`) |

## Arquitectura y entrenamiento

La pieza no tiene arquitectura neuronal: es un conjunto de reglas y expresiones de sustitución implementadas en TypeScript puro. Dos funciones principales componen la API:

- `speakNumbers(texto, idioma)` / `normaliseForSpeech(texto, idioma)`: detecta y reescribe cifras y símbolos hacia palabras. Cubre dinero (KES, TZS, UGX, RWF, francos, dólares), horas de reloj con la convención kiswahili (8:00 de la mañana se dice "saa mbili asubuhi"), fechas, porcentajes, medidas (kg, l, ml, km), ordinales, rangos, fracciones y decimales, números de teléfono y códigos (till, paybill, pedidos, cuentas) leídos dígito a dígito, y números planos con concordancia de clase nominal kiswahili ("mikate miwili", "watu wawili", "vitu vitatu"). Devuelve la cadena sustituida junto con un array `spans` que indica el tipo de cada reemplazo y si fue una conjetura.
- `readQuantities(texto)`: lee cantidades escritas en palabras en kiswahili ("mia mbili na hamsini", "elfu moja mia mbili", "laki mbili", con todas las formas concordantes), francés ("quatre-vingt-dix", "deux cent cinquante"), inglés y una lista cerrada de palabras Sheng para dinero (mbao = 20, soo = 100, thao y ngiri = 1.000, 2k, bob).

No se ha realizado entrenamiento con datos: las reglas se ajustaron manualmente y se evaluaron sobre dos conjuntos retenidos escritos a mano. El resultado de esa evaluación es la única métrica publicada. El paquete es puro (sin entorno, sin red) y, según la documentación, no lanza excepciones.

## Capacidades

- Normalización de números para TTS en kiswahili y francés: importes monetarios de varias divisas de África oriental, horas, fechas, porcentajes, medidas, ordinales, rangos, fracciones y decimales.
- Aplicación de la convención kiswahili de hora: reloj contado desde el amanecer.
- Concordancia gramatical de numerales con la clase nominal kiswahili (mikate miwili, watu wawili, vitu vitatu).
- Lectura dígito a dígito de teléfonos, números de till, paybill, pedidos y cuentas.
- Extracción inversa de cantidades escritas en palabras (kiswahili, francés, inglés) y de una lista cerrada de términos Sheng para dinero.
- Trazabilidad por spans: cada sustitución se etiqueta con su tipo y con marca de conjetura.
- Deja intacto el texto en inglés en `normaliseForSpeech` cuando no procede normalizar.
- Borrador experimental de kirundi (rn), desactivado por defecto mediante `{ kirundi: true }`.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso: no es un modelo generativo.

## Casos de uso

- Síntesis de voz para atención al cliente en kiswahili: el paquete detecta importes como "KSh 2,350" y los entrega al motor TTS como "shilingi elfu mbili mia tatu na hamsini", evitando lecturas incorrectas de cifras en contextos bancarios o de telecomunicaciones.
- Anuncios de horarios y agenda en TTS: convierte "saa 8:00 asubuhi" en "saa mbili asubuhi" según la convención kiswahili, lo que evita la confusión habitual entre el reloj de 24 horas y el reloj local contado desde el amanecer.
- Asistentes conversacionales para pedidos por voz: `readQuantities` extrae del habla transcrita expresiones como "unga kilo mbili na sukari pakiti 3" y devuelve 2 kg y 3 paquetes, lo que permite estructurar el pedido en un backend sin modelos adicionales.
- Normalización de códigos en respuesta de voz: números de till, paybill, pedidos y cuentas se leen dígito a dígito para mejorar la inteligibilidad en llamadas telefónicas con banda estrecha.
- Automatización de notificaciones financieras en agricultura o comercio informal: reconoce términos de Sheng para importes ("mbao tatu" = 60 KES, "thao", "ngiri", "2k") en la capa de lectura de cantidades, lo que reduce los fallos cuando el usuario dicta importes con jerga.
- Lector de precios en aplicaciones de comercio electrónico: la función `speakNumbers` reescribe precios, rangos y porcentajes de descuento en kiswahili antes de generar el audio del catálogo.
- Conformación de audios educativos en francés: la normalización de "quatre-vingt-dix" y "deux cent cinquante" en el sentido inverso permite evaluar transcripciones de ejercicios numéricos en francés.

## Benchmarks y rendimiento

El autor publica puntuaciones sobre dos conjuntos retenidos escritos a mano (el conjunto 2 se elaboró después de corregir los fallos del conjunto 1). Una fila se considera correcta cuando el texto hablado coincide con el esperado, ignorando mayúsculas y espacios:

| Idioma | Set 1 | Set 2 |
|---|---|---|
| sw | 37/37 | 17/18 |
| fr | 28/28 | 12/13 |
| en | 18/18 | 8/8 |
| total | 83/83 | 37/39 |

El autor advierte de que el set 1 se usó para corregir las reglas, por lo que no es una medida ciega; el set 2 está más cerca de serlo y sus dos fallos los imprime el evaluador. Las filas con números de teléfono, till, paybill o cuenta se excluyeron de los conjuntos publicados (7 del set 1 y 6 del set 2), de modo que los ficheros publicados son más pequeños que los conjuntos medidos internamente. El repositorio incluye el comando de evaluación: `node --experimental-strip-types score.ts eval/heldout.tsv`.

No se han publicado resultados de benchmarks comparativos frente a outras librerías de normalización en la información disponible.

## Requisitos de hardware

- No requiere GPU ni VRAM: es un paquete TypeScript de reglas, se ejecuta en CPU.
- Entorno mínimo: Node 22.6 o superior con soporte de ejecución directa de ficheros TypeScript (`node --experimental-strip-types`).
- Consumo de memoria despreciable; latencia del orden de microsegundos a milisegundos por cadena, sin datos de throughput publicados.
- Despliegue: no aplica vLLM, llama.cpp, Ollama o TGI. Se integra como dependencia en un servicio Node, en un worker de normalización de texto o en una función serverless.
- No hay estimaciones publicadas de latencia ni de rendimiento bajo carga; las cifras anteriores son una apreciación de la categoría, no datos de la documentación.

## Comparativa con modelos similares

No se han identificado en la información disponible librerías equivalentes de normalización numérica para kiswahili orientadas a TTS. Se resume el único objeto comparable implícito en la documentación:

| Elemento | Este paquete | Motor TTS sin normalización |
|---|---|---|
| Función | Convierte cifras y símbolos en palabras antes del TTS | Lee la cadena tal cual |
| Hora kiswahili (desde el amanecer) | Soportada | No soportada |
| Concordancia de clase nominal | Soportada | No aplica |
| Lectura inversa de cantidades en palabras | Soportada | No aplica |
| Sheng para dinero | Lista cerrada (mbao, soo, thao, ngiri, bob, 2k) | No |
| Licencia | MIT | Variable |
| Requisitos | Node 22.6+ | Depende del motor |

No disponible cualquier otra comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Redactado por el equipo con asistencia de IA y verificado solo sobre los conjuntos publicados; no ha sido revisado por un panel de hablantes nativos de kiswahili.
- Enfoque keniano primero (KSh, términos de M-Pesa): los importes de Tanzania y Uganda se leen, pero con menos pruebas.
- La lista de Sheng es reducida y no está revisada por un hablante nativo de Sheng; la interpretación de "mbao tatu" como 60 KES depende de esa lista cerrada.
- El borrador de kirundi (rn) está desactivado por defecto porque lo escribieron autores no nativos y espera revisión; activarlo puede introducir errores.
- No deduce unidades ausentes ("unga 2"): si el usuario no escribe la unidad, no se infiere.
- Ante entradas que no puede interpretar, devuelve el texto sin modificar en lugar de adivinar, lo que puede dejar cifras sin normalizar en el flujo TTS.
- Los conjuntos de prueba publicados excluyen filas con teléfonos, till, paybill y números de cuenta, por lo que la cobertura real de ese tipo de entradas no está acotada por las métricas publicadas.
- No aplica como modelo de generación, razonamiento ni agentes; su uso debe limitarse a la capa de normalización de texto antes o después de un motor de voz.
- Licencia MIT: uso comercial permitido con conservación del aviso de copyright y atribución a PANEOTECH PTY LTD.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rafiki-ai-paneotech/swahili-speech-numbers
- Script de evaluación citado en la model card: `eval/heldout.tsv` (en el repositorio del proyecto)
- No se han encontrado en la información disponible otros enlaces a paper, blog, repositorio público o demo.
