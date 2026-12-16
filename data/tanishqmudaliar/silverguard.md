# tanishqmudaliar/SilverGuard

## Resumen

SilverGuard (v2.0) es un clasificador de SMS fraudulentos y spam diseñado específicamente para el ecosistema de telecomunicaciones indio. Lo desarrolla tanishqmudaliar y se distribuye en Hugging Face bajo licencia MIT, con un pipeline de `text-classification` y pesos en formato ONNX. Su propuesta diferencial es el tamaño: el grafo ocupa 56 KB y la tabla de embeddings 15,3 MB, con una huella de RAM inferior a 15 MB, lo que lo hace viable en smartphones Android de gama baja (ARM Cortex-A53/A55).

A diferencia de los clasificadores basados en transformers, SilverGuard emplea una arquitectura híbrida de fusión temprana: una rama lingüística de embeddings FastText de n-gramas de caracteres (n entre 3 y 5, hash CRC de 32 bits en 60.000 cubetas, dimensión 64) y una rama tabular de 12 indicadores estructurales de telecomunicaciones procesados por un MLP de dos capas (12 → 32 → 32). Ambas se concatenan en un vector de 96 dimensiones y pasan por una cabeza de clasificación de 4 clases.

El modelo clasifica en cuatro categorías: Ham (0), Promocional (1), Spam comercial UCC (2) y Scam/Phishing (3), separando así publicidad no deseada de fraude malicioso. Soporta inglés, hindi, marathi, tamil, telugu, bengalí, guyaratí y hinglish romanizado, con normalización NFC que preserva las matras de los alfabetos índicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión dual: FastText subword character n-gram embeddings (EmbeddingBag 60.000×64, media) + MLP tabular (12→32→32, ReLU), fusión temprana en 96 dimensiones y cabeza 96→4 |
| Parametros totales | No disponible de forma explícita; la tabla de embeddings es de 60.000×64 (3,84 M valores) y el grafo ONNX ocupa 56 KB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clasificador de mensajes SMS individuales) |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye ya en ONNX (FP32 presumiblemente) |
| Idiomas soportados | Inglés, hindi, marathi, tamil, telugu, bengalí, guyaratí y hinglish romanizado |
| Licencia | MIT |
| Formato de pesos | ONNX (grafo de 56 KB + tabla de embeddings de 15,3 MB en el repositorio) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal ligera de dos ramas con fusión temprana, pensada para eliminar errores de vocabulario fuera de vocabulario (OOV) y minimizar el consumo de memoria en dispositivos móviles de gama baja. La rama lingüística usa n-gramas de caracteres de FastText (n entre 3 y 5), mapeados mediante hashing CRC de 32 bits determinista a 60.000 cubetas, agregados con `nn.EmbeddingBag` en modo media y dimensión 64. Esto la hace invariante a faltas ortográficas fonéticas del hinglish, leetspeak (`p0lice`, `k-y-c`) y jerga regional. La rama tabular procesa 12 indicadores estructurales: número de URL, acortadores de enlaces, enlaces a IP directa, descargas de APK, teléfonos de devolución de llamada, símbolos de moneda, señales de urgencia, palabras clave promocionales, ratio de mayúsculas, ratio de dígitos, longitud y códigos de escritura índica.

La fusión concatena los embeddings de 64 dimensiones con la salida de 32 del MLP, obteniendo un vector de 96 dimensiones que alimenta una cabeza de clasificación de 4 clases entrenada con pesos focales balanceados por clase. El entrenamiento se realizó sobre un conjunto unificado de 24.514 muestras (`silverguard_indic_unified.json`), con un split estratificado del 20 % (4.903 mensajes) como conjunto de test. Las fuentes de datos declaradas son `uciml/sms-spam-collection-dataset` y `junioralive/india-spam-sms-classification`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación de texto en 4 clases: Ham (0), Promocional (1), Spam comercial UCC (2) y Scam/Phishing (3).
- Detección de phishing, extorsión cibernética, intimidación de fuerzas de seguridad (CBI/Customs), desactivación falsa de KYC, fraudes de lotería y descargas de APK maliciosas.
- Separación entre publicidad comercial no deseada (violación de DND sin robo de credenciales) y fraude malicioso.
- Robustez ante hinglish, leetspeak y faltas ortográficas fonéticas gracias a los n-gramas de caracteres (sin OOV).
- Preservación del 100 % de las matras índicas mediante normalización canónica NFC.
- Multilingüe: inglés, hindi, marathi, tamil, telugu, bengalí, guyaratí y hinglish romanizado.
- Inferencia en CPU con ONNX Runtime, orientada a despliegue en Android (ARM Cortex-A53/A55) y entornos edge.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso ni modalidades de visión o audio.

## Casos de uso

- Filtrado de SMS en el cliente móvil: el modelo se ejecuta localmente en el teléfono con menos de 15 MB de RAM y ~1 ms de latencia, permitiendo clasificar cada SMS entrante antes de mostrarlo al usuario sin enviar datos a la nube.
- Protección contra estafas de "arresto digital" y extorsión: detecta mensajes que suplantan a CBI, aduanas o fuerzas de seguridad con amenazas de arresto y solicitudes de contacto inmediato, clase 3 del taxonomía.
- Detección de phishing bancario: identifica mensajes con enlaces acortados, dominios sospechosos o solicitudes de actualización de KYC/PAN, como el ejemplo del widget con enlace `bit.ly/sbi-kyc`.
- Cumplimiento de TRAI DLT: distingue remitentes registrados con sufijo `-P` (promocional legítimo) de números de 10 dígitos no registrados que envían spam comercial (clase 2), útil para operadores y agregadores que aplican políticas DND.
- Moderación en pasarelas SMS y agregadores: clasificación por lotes de mensajes antes de la entrega para bloquear campañas de spam UCC y phishing sin penalizar notificaciones legítimas de bancos o servicios.
- Detección de descargas de APK maliciosas: la rama tabular captura indicadores como descargas de APK y enlaces a IP directa, señales típicas de campañas de malware distribuido por SMS.
- Análisis forense y estudios de seguridad: clasificación de corpus históricos de SMS para cuantificar la prevalencia de spam y fraude en redes índicas, con etiquetas separadas para publicidad y fraude.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados), evaluados sobre el conjunto `SilverGuard-Indic-Unified-24k`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9494 |
| Macro F1 | 0,8996 |

Desglose por clase en el conjunto de test de 4.903 mensajes (declarado por el autor):

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| Ham (0) | 0,9793 | 0,9736 | 0,9764 | 3.403 |
| Promocional (1) | 0,8533 | 0,8828 | 0,8678 | 145 |
| Spam comercial UCC (2) | 0,8399 | 0,8488 | 0,8443 | 377 |
| Scam/Phishing (3) | 0,9039 | 0,9141 | 0,9090 | 978 |
| Media macro | 0,8941 | 0,9048 | 0,8994 | 4.903 |

Comparación de rendimiento en hardware edge declarada por el autor frente a un baseline MobileBERT FP32:

| Metrica | SilverGuard v2.0 | MobileBERT FP32 |
|---|---|---|
| Tamano del modelo | 56 KB grafo + 15,3 MB pesos | 105 MB |
| Latencia de inferencia (CPU) | ~0,8–1,2 ms | 18–25 ms |
| Huella de RAM pico | < 15 MB | ~120 MB |
| Manejo de hinglish/leetspeak | N-gramas de caracteres (sin OOV) | Alto OOV |
| Preservación de matras índicas | 100 % (NFC) | Borradas por tokenizadores ASCII |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: menos de 15 MB de RAM pico según el autor (inferior a 22 MB en el artefacto ONNX completo de 15,4 MB).
- GPU recomendadas: no requiere GPU; está diseñado para CPU. Funciona en ARM Cortex-A53/A55 de smartphones Android.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU; el despliegue objetivo es móvil y edge.
- Opciones de despliegue: ONNX Runtime (CPU), integración en Android/iOS/Flutter. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: ~0,8–1,2 ms por inferencia en CPU según el autor, frente a 18–25 ms del baseline MobileBERT.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SilverGuard v2.0 | 56 KB grafo + 15,3 MB embeddings | No disponible | Accuracy 94,94 %, Macro F1 89,96 % | MIT | Hugging Face (ONNX) |
| MobileBERT FP32 (baseline citado) | 105 MB | No disponible | No disponible en la información | No disponible | No disponible |
| Otros clasificadores de SMS spam | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación disponible en la información proporcionada es frente al baseline MobileBERT FP32, donde SilverGuard reduce el tamaño en más de un orden de magnitud y la latencia de 18–25 ms a ~1 ms, a costa de una arquitectura más simple sin atención. No se dispone de datos de benchmarks de otros clasificadores de spam SMS para comparar.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados en el `model-index`.
- El conjunto de evaluación es propio y personalizado (`SilverGuard-Indic-Unified-24k`), lo que limita la comparabilidad con otros modelos.
- La clase Promocional tiene un soporte bajo (145 muestras) y el F1 más bajo del desglose (0,8678), lo que indica menor fiabilidad en esa categoría.
- La clasificación se limita a mensajes SMS individuales; no está diseñado para documentos largos, conversaciones multi-turno ni contextos extensos.
- No dispone de capacidades de generación, razonamiento, código, matemáticas, visión ni tool calling.
- El rendimiento en idiomas índicos distintos de los siete declarados y en variedades no cubiertas del hinglish no está documentado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación, especialmente en mensajes ambiguos entre promocional y spam.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo se distribuye sin garantías y sin un proceso de validación independiente publicado.
- El despliegue en producción debería acompañarse de una capa de revisión humana o de umbrales de confianza, dado que el modelo no expone en la información disponible una calibración de probabilidades documentada.

## Enlaces

- Hugging Face: https://huggingface.co/tanishqmudaliar/SilverGuard
- Repositorio GitHub: https://github.com/tanishqmudaliar/SilverGuard
- Dataset UCI SMS Spam Collection: https://huggingface.co/datasets/uciml/sms-spam-collection-dataset
- Dataset India Spam SMS Classification: https://huggingface.co/datasets/junioralive/india-spam-sms-classification
