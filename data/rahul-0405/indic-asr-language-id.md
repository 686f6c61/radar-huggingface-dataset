# rahul-0405/indic-asr-language-id

## Resumen

Indic ASR Language ID es un clasificador de idioma diseñado específicamente para transcripciones de voz en el contexto de la India, donde los motores de reconocimiento automático del habla (ASR) pueden producir texto en cualquier combinación de idioma y sistema de escritura. El modelo resuelve un problema concreto: identificar qué idioma se habló y en qué escritura se transcribió, incluyendo casos de code-mixing como hindi romanizado (hinglish) o inglés escrito en devanagari. Lo desarrolla el usuario rahul-0405 y se distribuye bajo licencia CC BY-SA 4.0.

Técnicamente no es un transformer: son once modelos ONNX independientes (uno por sistema de escritura) que combinan TF-IDF de fragmentos de 1 a 4 caracteres con regresión logística, precedidos por un enrutamiento basado en reglas. El conjunto pesa 0,2 GB y clasifica en aproximadamente 0,1 ms por texto en un solo núcleo de CPU, sin necesidad de GPU. Cubre 26 idiomas en su escritura habitual, 11 idiomas indios en alfabeto latino y 9 combinaciones de inglés en escrituras índicas.

Su relevancia actual radica en que ataca un problema real de producción en pipelines de ASR multilingüe: decidir a qué modelo de normalización, traducción o enrutamiento enviar cada transcripción. La granularidad de sus etiquetas (idioma hablado más escritura) y su detección explícita de code-mixing lo hacen útil como componente previo en arquitecturas de voz a texto para el mercado indio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de 11 clasificadores ONNX de regresión logística sobre TF-IDF de n-gramas de caracteres (char_wb, 1-4), con enrutamiento por reglas de escritura |
| Parametros totales | No disponible (no se publica el número de coeficientes; el repo completo ocupa 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clasificación por línea o por conjunto de intervenciones de un hablante; no hay ventana formal) |
| Tipos de cuantizacion | No aplica; los pesos ya se distribuyen en formato ONNX (opset 18, IR version 9) |
| Idiomas soportados | 26 idiomas en escritura habitual: en, hi, bn, mr, gu, pa, ta, te, kn, ml, or, as, ur, ne, ar, fa, es, fr, de, pt, ru, zh, ja, ko, id, tr; más 11 idiomas indios en latín (hi-Latn, bn-Latn, mr-Latn, gu-Latn, pa-Latn, ta-Latn, te-Latn, kn-Latn, ml-Latn, or-Latn, as-Latn) y 9 etiquetas de inglés en escritura índica (en-Deva, en-Beng, en-Guru, en-Gujr, en-Orya, en-Taml, en-Telu, en-Knda, en-Mlym) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (un fichero por escritura en `models/
